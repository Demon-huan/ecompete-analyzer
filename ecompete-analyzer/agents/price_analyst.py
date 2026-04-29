from collections import defaultdict
from agents.base import BaseAgent
from utils.models import Product, PriceRecord, PriceInsight

class PriceAnalystAgent(BaseAgent):
    def __init__(self): super().__init__("PriceAnalyst")
    def execute(self, task):
        products, history = task["products"], task.get("price_history",[])
        insights = [self._analyze(cat,[p for p in products if p.category==cat],history) for cat in set(p.category for p in products)]
        matrix = defaultdict(dict)
        for p in products: matrix[p.name][p.platform.value]={"price":p.price,"original":p.original_price,"discount":p.discount_rate,"sales":p.sales}
        return {"insights":insights,"price_matrix":dict(matrix),"alerts":[f"?? {p.name} 在{p.platform.value}大幅降价{p.discount_rate}%（￥{p.original_price}→￥{p.price}）" for p in products if p.discount_rate>=15]}
    def _analyze(self, cat, products, history):
        pp = defaultdict(list)
        for p in products: pp[p.platform.value].append(p.price)
        avg = {k:round(sum(v)/len(v),2) for k,v in pp.items()}
        if avg:
            mn,mx=min(avg,key=avg.get),max(avg,key=avg.get)
            diff=round((avg[mx]-avg[mn])/avg[mn]*100,1)
        else: mn=mx=""; diff=0
        daily=defaultdict(list)
        for r in history: daily[r.recorded_at.strftime("%m-%d")].append(r.price)
        days=sorted(daily)
        if len(days)>=2:
            f,l=sum(daily[days[0]])/len(daily[days[0]]),sum(daily[days[-1]])/len(daily[days[-1]])
            ch=(l-f)/f*100
            trend=f"?? 上涨{ch:.1f}%" if ch>2 else f"?? 下跌{abs(ch):.1f}%" if ch<-2 else "?? 持平"
        else: trend="数据不足"
        alert=f"?? {cat}跨平台价差达{diff}%，建议关注低价平台" if diff>10 else ""
        return PriceInsight(category=cat,avg_price_by_platform=avg,min_price_platform=mn,max_price_platform=mx,price_diff_pct=diff,trend=trend,alert=alert)
