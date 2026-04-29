from datetime import datetime
from agents.base import BaseAgent
from utils.models import CompetitorReport
from utils.config import OUTPUT_DIR

class ReportGeneratorAgent(BaseAgent):
    def __init__(self): super().__init__("ReportGenerator")
    def execute(self, task):
        cr,pr,pm = task["crawler_result"],task["price_result"],task["promotion_result"]
        products,insights,alerts = cr["products"],pr["insights"],pr.get("alerts",[])
        pa_list,pi = pm["competitive_analysis"],pm["impact_estimate"]
        findings = []
        md = max(insights,key=lambda x:x.price_diff_pct,default=None)
        if md and md.price_diff_pct>0: findings.append(f"?? {md.category}品类跨平台价差最大，达{md.price_diff_pct}% | 最低:{md.min_price_platform} | 最高:{md.max_price_platform}")
        for i in insights:
            if "上涨" in i.trend or "下跌" in i.trend: findings.append(f"?? {i.category}近期价格{i.trend}")
        findings.extend(alerts[:5])
        if pa_list: findings.append(f"??? 发现{len(pa_list)}款商品存在跨平台促销竞争")
        recs = []
        for i in insights:
            if i.price_diff_pct>10: recs.append(f"?? {i.category}：{i.min_price_platform}价格最优，建议重点关注")
        if pa_list: recs.append("?? 多款商品存在跨平台促销竞争，建议及时跟进")
        if not recs: recs.append("? 当前各平台价格差异较小，竞争格局稳定")
        report = CompetitorReport(title="电商竞品动态分析报告",platforms_analyzed=list(set(p.platform.value for p in products)),
            products_scanned=len(products),price_insights=insights,promotions=cr.get("promotions",[]),key_findings=findings,recommendations=recs)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        L = [f"# {report.title}","",f"> 生成时间: {now}",f"> 分析平台: {', '.join(report.platforms_analyzed)}",f"> 扫描商品: {report.products_scanned}件","","---","","## ?? 核心发现",""]
        for i,f in enumerate(findings,1): L.append(f"{i}. {f}")
        L+=["","---","","## ?? 跨平台价格对比",""]
        for name,plats in pr.get("price_matrix",{}).items():
            L+=[f"### {name}","","| 平台 | 现价 | 原价 | 折扣 | 销量 |","|------|------|------|------|------|"]
            for pl,info in plats.items(): L.append(f"| {pl} | ￥{info['price']:,.0f} | ￥{info['original']:,.0f} | {info['discount']}% | {info['sales']:,} |")
            L.append("")
        L+=["## ?? 品类价格分析",""]
        for ins in insights:
            L+=[f"### {ins.category}","",f"- **价格趋势**: {ins.trend}",f"- **最低价平台**: {ins.min_price_platform}",f"- **最高价平台**: {ins.max_price_platform}",f"- **跨平台价差**: {ins.price_diff_pct}%"]
            if ins.alert: L.append(f"- {ins.alert}")
            L.append("")
            if ins.avg_price_by_platform:
                L+=["| 平台 | 均价 |","|------|------|"]
                for pl,av in sorted(ins.avg_price_by_platform.items(),key=lambda x:x[1]): L.append(f"| {pl} | ￥{av:,.2f} |")
                L.append("")
        L+=["## ??? 促销活动分析",""]
        s=pm["summary"]
        L.append(f"**当前活跃促销**: {s.get('total_promotions',0)}个")
        L.append("")
        if s.get("by_platform"):
            L.append("**各平台促销**:")
            for pl,ts in s["by_platform"].items(): L.append(f"- **{pl}**: {', '.join(ts)}")
            L.append("")
        if pi:
            L.append("**促销影响评估**:")
            for im in pi: L.append(f"- {im}")
            L.append("")
        if pa_list:
            L+=["## ?? 跨平台促销竞争",""]
            for item in pa_list:
                L+=[f"**{item['商品']}**","","| 平台 | 原价 | 促销后 |","|------|------|--------|"]
                for pl,ps in item["各平台价格"].items(): L.append(f"| {pl} | ￥{ps['原价']:,.0f} | ￥{ps['促销后']:,.0f} |")
                L+=[f"- 涉及促销: {', '.join(item['涉及促销'])}",""]
        L+=["---","","## ?? 策略建议",""]
        for i,r in enumerate(recs,1): L.append(f"{i}. {r}")
        L+=["","---","",f"*报告由eCompete多Agent分析系统自动生成 | {now}*"]
        md_text = "\n".join(L)
        fn = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        fp = OUTPUT_DIR / fn
        fp.write_text(md_text,encoding="utf-8")
        return str(fp)
