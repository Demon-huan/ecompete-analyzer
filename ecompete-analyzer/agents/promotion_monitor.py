from collections import defaultdict
from agents.base import BaseAgent
from utils.models import Promotion, Product

class PromotionMonitorAgent(BaseAgent):
    def __init__(self): super().__init__("PromotionMonitor")
    def execute(self, task):
        promos, products = task["promotions"], task.get("products",[])
        bp,bt = defaultdict(list),defaultdict(int)
        for p in promos: bp[p.platform.value].append(p.title); bt[p.promo_type]+=1
        summary = {"total_promotions":len(promos),"by_platform":dict(bp),"by_type":dict(bt)}
        sku_p = defaultdict(list)
        for p in promos:
            for s in p.affected_skus: sku_p[s].append(p)
        s2p = {p.sku_id:p for p in products}
        analysis = []
        for sku,prs in sku_p.items():
            if sku not in s2p: continue
            prod = s2p[sku]; pp = {}
            for p in products:
                if p.name==prod.name:
                    eff=p.price
                    for pr in prs:
                        if p.sku_id in pr.affected_skus and pr.discount_amount>0 and p.price>=pr.min_spend: eff-=pr.discount_amount
                    pp[p.platform.value]={"原价":p.price,"促销后":max(eff,0)}
            if len(pp)>1: analysis.append({"商品":prod.name,"各平台价格":pp,"涉及促销":[pr.title for pr in prs]})
        impacts = []
        for pr in promos:
            aff=[p for p in products if p.sku_id in pr.affected_skus]
            ts=sum(p.sales for p in aff)
            if pr.discount_amount>0: impacts.append(f"?? {pr.title}（{pr.platform.value}）: {pr.description} | 覆盖{len(aff)}款，销量{ts:,}件，每件省￥{pr.discount_amount:.0f}")
            else: impacts.append(f"??? {pr.title}（{pr.platform.value}）: {pr.description} | 覆盖{len(aff)}款")
        return {"summary":summary,"competitive_analysis":analysis,"impact_estimate":impacts}
