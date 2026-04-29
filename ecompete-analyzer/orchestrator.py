from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box
from agents.crawler import CrawlerAgent
from agents.price_analyst import PriceAnalystAgent
from agents.promotion_monitor import PromotionMonitorAgent
from agents.report_generator import ReportGeneratorAgent
console = Console()

class Orchestrator:
    def __init__(self):
        self.crawler=CrawlerAgent(); self.price_analyst=PriceAnalystAgent()
        self.promotion_monitor=PromotionMonitorAgent(); self.report_generator=ReportGeneratorAgent()
        self.agents=[self.crawler,self.price_analyst,self.promotion_monitor,self.report_generator]
    def run(self, categories=None):
        console.print(Panel.fit("[bold white]?? eCompete[/bold white]\n[dim]多Agent协作电商竞品动态分析系统[/dim]",border_style="bright_blue",padding=(1,3)))
        task={"categories":categories or []}
        console.print(); console.rule("[bold blue]?? Step 1: 数据采集")
        cr=self.crawler.run(task)
        products=cr["products"]
        console.print(f"  采集到[bold]{len(products)}[/bold]款商品，[bold]{len(cr['promotions'])}[/bold]个促销")
        console.print(); console.rule("[bold blue]?? Step 2: 并行分析")
        pr=self.price_analyst.run({"products":products,"price_history":cr["price_history"]})
        pm=self.promotion_monitor.run({"promotions":cr["promotions"],"products":products})
        console.print(); console.rule("[bold blue]?? Step 3: 报告生成")
        path=self.report_generator.run({"crawler_result":cr,"price_result":pr,"promotion_result":pm})
        console.print(); console.rule("[bold green]? 分析完成")
        t=Table(title="Agent执行统计",box=box.ROUNDED,show_lines=True)
        t.add_column("Agent",style="cyan"); t.add_column("完成",justify="right"); t.add_column("错误",justify="right"); t.add_column("耗时",justify="right")
        for a in self.agents:
            s=a.stats; t.add_row(a.name,str(s["tasks_completed"]),str(s["errors"]),f"{s['total_time_ms']:.0f}ms" if s["tasks_completed"]>0 else "-")
        console.print(t)
        console.print(f"\n  ?? 报告: [bold green]{path}[/bold green]\n")
        return path
