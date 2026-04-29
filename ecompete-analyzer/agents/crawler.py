import random
from datetime import datetime, timedelta
from agents.base import BaseAgent
from utils.models import Product, PriceRecord, Platform, Promotion

DEMO_PRODUCTS = {
    "手机":[
        {"name":"iPhone 16 Pro Max 256GB","sku":"JD-P16PM","platform":Platform.JD,"price":9299,"original":9999,"shop":"Apple旗舰店","sales":58200,"rating":4.9},
        {"name":"iPhone 16 Pro Max 256GB","sku":"TB-P16PM","platform":Platform.TAOBAO,"price":9199,"original":9999,"shop":"天猫Apple旗舰","sales":42100,"rating":4.9},
        {"name":"iPhone 16 Pro Max 256GB","sku":"PDD-P16PM","platform":Platform.PDD,"price":8899,"original":9999,"shop":"Apple百亿补贴","sales":126800,"rating":4.8},
        {"name":"小米15 Ultra 512GB","sku":"JD-MI15U","platform":Platform.JD,"price":5999,"original":6299,"shop":"小米旗舰店","sales":31500,"rating":4.8},
        {"name":"小米15 Ultra 512GB","sku":"TB-MI15U","platform":Platform.TAOBAO,"price":5899,"original":6299,"shop":"天猫小米旗舰","sales":28700,"rating":4.8},
        {"name":"小米15 Ultra 512GB","sku":"PDD-MI15U","platform":Platform.PDD,"price":5699,"original":6299,"shop":"小米百亿补贴","sales":67200,"rating":4.7},
        {"name":"华为Mate 70 Pro 512GB","sku":"JD-HM70P","platform":Platform.JD,"price":6999,"original":6999,"shop":"华为旗舰店","sales":45600,"rating":4.9},
        {"name":"华为Mate 70 Pro 512GB","sku":"TB-HM70P","platform":Platform.TAOBAO,"price":6999,"original":6999,"shop":"天猫华为旗舰","sales":38900,"rating":4.9},
        {"name":"华为Mate 70 Pro 512GB","sku":"PDD-HM70P","platform":Platform.PDD,"price":6799,"original":6999,"shop":"华为百亿补贴","sales":89300,"rating":4.8},
        {"name":"三星Galaxy S25 Ultra","sku":"JD-SS25U","platform":Platform.JD,"price":9699,"original":10199,"shop":"三星旗舰店","sales":12300,"rating":4.7},
        {"name":"三星Galaxy S25 Ultra","sku":"TB-SS25U","platform":Platform.TAOBAO,"price":9499,"original":10199,"shop":"天猫三星旗舰","sales":9800,"rating":4.7},
        {"name":"三星Galaxy S25 Ultra","sku":"PDD-SS25U","platform":Platform.PDD,"price":9199,"original":10199,"shop":"三星百亿补贴","sales":21500,"rating":4.6},
    ],
    "笔记本电脑":[
        {"name":"MacBook Pro 14 M4 Pro","sku":"JD-MBP14","platform":Platform.JD,"price":14999,"original":15999,"shop":"Apple旗舰店","sales":8900,"rating":4.9},
        {"name":"MacBook Pro 14 M4 Pro","sku":"TB-MBP14","platform":Platform.TAOBAO,"price":14799,"original":15999,"shop":"天猫Apple旗舰","sales":6200,"rating":4.9},
        {"name":"MacBook Pro 14 M4 Pro","sku":"PDD-MBP14","platform":Platform.PDD,"price":14299,"original":15999,"shop":"Apple百亿补贴","sales":15600,"rating":4.8},
        {"name":"联想ThinkPad X1 Carbon","sku":"JD-TPX1C","platform":Platform.JD,"price":10999,"original":12499,"shop":"联想旗舰店","sales":5200,"rating":4.8},
        {"name":"联想ThinkPad X1 Carbon","sku":"TB-TPX1C","platform":Platform.TAOBAO,"price":10899,"original":12499,"shop":"天猫联想旗舰","sales":4100,"rating":4.8},
        {"name":"联想ThinkPad X1 Carbon","sku":"PDD-TPX1C","platform":Platform.PDD,"price":10499,"original":12499,"shop":"联想百亿补贴","sales":8700,"rating":4.7},
        {"name":"华为MateBook X Pro","sku":"JD-MBXPRO","platform":Platform.JD,"price":11999,"original":12999,"shop":"华为旗舰店","sales":6100,"rating":4.8},
        {"name":"华为MateBook X Pro","sku":"TB-MBXPRO","platform":Platform.TAOBAO,"price":11899,"original":12999,"shop":"天猫华为旗舰","sales":4800,"rating":4.8},
        {"name":"华为MateBook X Pro","sku":"PDD-MBXPRO","platform":Platform.PDD,"price":11599,"original":12999,"shop":"华为百亿补贴","sales":9300,"rating":4.7},
    ],
    "耳机":[
        {"name":"AirPods Pro 3","sku":"JD-APP3","platform":Platform.JD,"price":1899,"original":1999,"shop":"Apple旗舰店","sales":95200,"rating":4.9},
        {"name":"AirPods Pro 3","sku":"TB-APP3","platform":Platform.TAOBAO,"price":1849,"original":1999,"shop":"天猫Apple旗舰","sales":72100,"rating":4.9},
        {"name":"AirPods Pro 3","sku":"PDD-APP3","platform":Platform.PDD,"price":1699,"original":1999,"shop":"Apple百亿补贴","sales":186500,"rating":4.8},
        {"name":"索尼WH-1000XM6","sku":"JD-SWH6","platform":Platform.JD,"price":2499,"original":2899,"shop":"索尼旗舰店","sales":18700,"rating":4.8},
        {"name":"索尼WH-1000XM6","sku":"TB-SWH6","platform":Platform.TAOBAO,"price":2399,"original":2899,"shop":"天猫索尼旗舰","sales":14200,"rating":4.8},
        {"name":"索尼WH-1000XM6","sku":"PDD-SWH6","platform":Platform.PDD,"price":2199,"original":2899,"shop":"索尼百亿补贴","sales":35600,"rating":4.7},
        {"name":"华为FreeBuds Pro 4","sku":"JD-HFBP4","platform":Platform.JD,"price":1199,"original":1299,"shop":"华为旗舰店","sales":42300,"rating":4.8},
        {"name":"华为FreeBuds Pro 4","sku":"TB-HFBP4","platform":Platform.TAOBAO,"price":1149,"original":1299,"shop":"天猫华为旗舰","sales":35800,"rating":4.8},
        {"name":"华为FreeBuds Pro 4","sku":"PDD-HFBP4","platform":Platform.PDD,"price":1099,"original":1299,"shop":"华为百亿补贴","sales":68900,"rating":4.7},
    ],
    "平板电脑":[
        {"name":"iPad Pro M4 13寸","sku":"JD-IPDP","platform":Platform.JD,"price":8999,"original":9499,"shop":"Apple旗舰店","sales":21300,"rating":4.9},
        {"name":"iPad Pro M4 13寸","sku":"TB-IPDP","platform":Platform.TAOBAO,"price":8899,"original":9499,"shop":"天猫Apple旗舰","sales":18600,"rating":4.9},
        {"name":"iPad Pro M4 13寸","sku":"PDD-IPDP","platform":Platform.PDD,"price":8599,"original":9499,"shop":"Apple百亿补贴","sales":34200,"rating":4.8},
        {"name":"华为MatePad Pro 13.2","sku":"JD-HMPP","platform":Platform.JD,"price":4999,"original":5499,"shop":"华为旗舰店","sales":15600,"rating":4.8},
        {"name":"华为MatePad Pro 13.2","sku":"TB-HMPP","platform":Platform.TAOBAO,"price":4899,"original":5499,"shop":"天猫华为旗舰","sales":12800,"rating":4.8},
        {"name":"华为MatePad Pro 13.2","sku":"PDD-HMPP","platform":Platform.PDD,"price":4699,"original":5499,"shop":"华为百亿补贴","sales":28900,"rating":4.7},
    ],
    "智能手表":[
        {"name":"Apple Watch Ultra 3","sku":"JD-AWU3","platform":Platform.JD,"price":5999,"original":6299,"shop":"Apple旗舰店","sales":12400,"rating":4.9},
        {"name":"Apple Watch Ultra 3","sku":"TB-AWU3","platform":Platform.TAOBAO,"price":5899,"original":6299,"shop":"天猫Apple旗舰","sales":9800,"rating":4.9},
        {"name":"Apple Watch Ultra 3","sku":"PDD-AWU3","platform":Platform.PDD,"price":5699,"original":6299,"shop":"Apple百亿补贴","sales":21500,"rating":4.8},
        {"name":"华为Watch GT5 Pro","sku":"JD-HWGT5","platform":Platform.JD,"price":2488,"original":2688,"shop":"华为旗舰店","sales":28900,"rating":4.8},
        {"name":"华为Watch GT5 Pro","sku":"TB-HWGT5","platform":Platform.TAOBAO,"price":2388,"original":2688,"shop":"天猫华为旗舰","sales":24100,"rating":4.8},
        {"name":"华为Watch GT5 Pro","sku":"PDD-HWGT5","platform":Platform.PDD,"price":2288,"original":2688,"shop":"华为百亿补贴","sales":45600,"rating":4.7},
    ],
}

DEMO_PROMOTIONS = [
    {"platform":Platform.JD,"title":"京东618开门红","type":"满减","desc":"每满300减50","min":300,"discount":50,"skus":["JD-P16PM","JD-MI15U","JD-HM70P"]},
    {"platform":Platform.JD,"title":"京东数码超级品类日","type":"折扣","desc":"指定商品8.5折","min":0,"discount":0,"skus":["JD-TPX1C","JD-MBXPRO"]},
    {"platform":Platform.TAOBAO,"title":"天猫618狂欢季","type":"满减","desc":"跨店每满200减30","min":200,"discount":30,"skus":["TB-P16PM","TB-MI15U"]},
    {"platform":Platform.TAOBAO,"title":"天猫数码尖货节","type":"优惠券","desc":"领券减200元","min":1000,"discount":200,"skus":["TB-MBP14","TB-IPDP"]},
    {"platform":Platform.PDD,"title":"拼多多百亿补贴加码","type":"限时秒杀","desc":"百亿补贴价再降100","min":0,"discount":100,"skus":["PDD-P16PM","PDD-APP3"]},
    {"platform":Platform.PDD,"title":"拼多多数码大牌日","type":"折扣","desc":"指定品牌9折封顶","min":0,"discount":0,"skus":["PDD-MI15U","PDD-HM70P"]},
]

class CrawlerAgent(BaseAgent):
    def __init__(self): super().__init__("CrawlerAgent")
    def execute(self, task):
        categories = task.get("categories") or list(DEMO_PRODUCTS.keys())
        products = []
        for cat in categories:
            if cat in DEMO_PRODUCTS:
                for p in DEMO_PRODUCTS[cat]:
                    products.append(Product(sku_id=p["sku"],name=p["name"],platform=p["platform"],
                        price=p["price"],original_price=p["original"],shop_name=p["shop"],category=cat,sales=p["sales"],rating=p["rating"]))
        price_history = []
        for prod in products:
            for d in range(7,0,-1):
                price_history.append(PriceRecord(prod.sku_id,prod.platform,round(prod.price*(1+random.uniform(-0.03,0.03)),2),datetime.now()-timedelta(days=d)))
            price_history.append(PriceRecord(prod.sku_id,prod.platform,prod.price,datetime.now()))
        promotions = [Promotion(platform=p["platform"],title=p["title"],promo_type=p["type"],description=p["desc"],
            min_spend=p["min"],discount_amount=p["discount"],affected_skus=p["skus"]) for p in DEMO_PROMOTIONS]
        return {"products":products,"price_history":price_history,"promotions":promotions}
