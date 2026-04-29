import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
from rich.console import Console
console = Console()

@dataclass
class AgentMessage:
    sender:str; receiver:str; msg_type:str; payload:Any
    timestamp:datetime=field(default_factory=datetime.now); correlation_id:str=""

class BaseAgent(ABC):
    def __init__(self,name:str):
        self.name=name; self.inbox=[]; self.outbox=[]
        self.stats={"tasks_completed":0,"errors":0,"total_time_ms":0}
    def receive(self,msg): self.inbox.append(msg)
    def send(self,receiver,msg_type,payload,corr=""):
        m=AgentMessage(self.name,receiver,msg_type,payload,correlation_id=corr)
        self.outbox.append(m); return m
    @abstractmethod
    def execute(self,task): ...
    def run(self,task):
        console.print(f"  [bold cyan]?? [{self.name}][/bold cyan] 开始执行...")
        start=time.time()
        try:
            result=self.execute(task)
            elapsed=(time.time()-start)*1000
            self.stats["tasks_completed"]+=1; self.stats["total_time_ms"]+=elapsed
            console.print(f"  [bold green]? [{self.name}][/bold green] 完成 ({elapsed:.0f}ms)")
            return result
        except Exception as e:
            self.stats["errors"]+=1
            console.print(f"  [bold red]? [{self.name}][/bold red] 错误: {e}")
            raise
