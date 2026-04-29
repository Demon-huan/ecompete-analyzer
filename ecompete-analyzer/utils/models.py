from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional
from enum import Enum

class Platform(Enum):
    JD="京东"; TAOBAO="淘宝"; PDD="拼多多"; AMAZON="Amazon"; DEMO="模拟平台"

@dataclass
class Product:
    sku_id:str; name:str; platform:Platform; price:float; original_price:float
    url:str=""; shop_name:str=""; category:str=""; sales:int=0; rating:float=0.0
    reviews_count:int=0; in_stock:bool=True; crawled_at:datetime=field(default_factory=datetime.now)
    @property
    def discount_rate(self):
        return round((1-self.price/self.original_price)*100,1) if self.original_price>0 else 0.0

@dataclass
class Promotion:
    platform:Platform; title:str; promo_type:str; description:str
    start_time:Optional[datetime]=None; end_time:Optional[datetime]=None
    min_spend:float=0.0; discount_amount:float=0.0; affected_skus:list=field(default_factory=list)

@dataclass
class PriceRecord:
    sku_id:str; platform:Platform; price:float; recorded_at:datetime

@dataclass
class PriceInsight:
    category:str; avg_price_by_platform:dict=field(default_factory=dict)
    min_price_platform:str=""; max_price_platform:str=""
    price_diff_pct:float=0.0; trend:str=""; alert:str=""

@dataclass
class CompetitorReport:
    title:str; generated_at:datetime=field(default_factory=datetime.now)
    platforms_analyzed:list=field(default_factory=list); products_scanned:int=0
    price_insights:list=field(default_factory=list); promotions:list=field(default_factory=list)
    key_findings:list=field(default_factory=list); recommendations:list=field(default_factory=list); summary:str=""
