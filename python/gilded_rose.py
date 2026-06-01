# -*- coding: utf-8 -*-
from abc import ABC, abstractmethod

class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        default_product_strategy = DefaultProductStrategy()
        aged_brie_strategy = AgedBrieStrategy()
        sulfuras_strategy = SulfurasStrategy()
        backstage_pass_strategy = BackstagePassStrategy()
        conjured_strategy = ConjuredStrategy()
        product_context = Context(default_product_strategy)



        for item in self.items:
            product_context.strategy(default_product_strategy)

            if item.name == "Aged Brie":
                product_context.strategy(aged_brie_strategy)
            
            if item.name == "Sulfuras, Hand of Ragnaros":
                product_context.strategy(sulfuras_strategy)

            if item.name == "Backstage passes to a TAFKAL80ETC concert":
                product_context.strategy(backstage_pass_strategy)
            
            if item.name == "Conjured":
                product_context.strategy(conjured_strategy)

            item = product_context.update_quality(item)

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)

class ProductUpdateStrategy(ABC):
    @abstractmethod
    def update_quality(self, item: Item) -> Item:
        pass

    def checkQualityLimits(self, item: Item) -> Item:
        if item.quality > 50:
            item.quality = 50

        if item.quality < 0:
            item.quality = 0

        return item
    
    def updateSellIn(self, item: Item) -> Item:
        item.sell_in = item.sell_in - 1
        return item

        
# Product strategies
## Implement one strategy per type of product
class DefaultProductStrategy(ProductUpdateStrategy):
    def update_quality(self, item) -> Item:
        if item.sell_in > 0:
            item.quality = item.quality - 1
        else:
            item.quality = item.quality - 2

        item = self.checkQualityLimits(item)
        item = self.updateSellIn(item)

        return item 
class AgedBrieStrategy(ProductUpdateStrategy):
    def update_quality(self, item: Item) -> Item:
        if item.sell_in > 0:
            item.quality = item.quality + 1
        else:
            item.quality = item.quality + 2

        item = self.checkQualityLimits(item)
        item = self.updateSellIn(item)
        
        return item
    
class SulfurasStrategy(ProductUpdateStrategy):
    def update_quality(self, item) -> Item:
        return item

class BackstagePassStrategy(ProductUpdateStrategy):
    def update_quality(self, item) -> Item:
        if item.sell_in > 10:
            item.quality = item.quality + 1
        if item.sell_in <= 10 and item.sell_in > 5:
            item.quality = item.quality + 2
        if item.sell_in <= 5 and item.sell_in > 0:
            item.quality = item.quality + 3
        if item.quality <= 0:
            item.quality = 0

        item = self.checkQualityLimits(item)
        item = self.updateSellIn(item)

        return item
    
class ConjuredStrategy(ProductUpdateStrategy):
    def update_quality(self, item) -> Item:
        if item.sell_in > 0:
            item.quality = item.quality - 2
        else:
            item.quality = item.quality - 4

        item = self.checkQualityLimits(item)
        item = self.updateSellIn(item)

        return item

class Context():
    def __init__(self, strategy: ProductUpdateStrategy):
        self._product_update_strategy = strategy
        
    def strategy(self) -> ProductUpdateStrategy:
        return self._product_update_strategy
    
    def strategy(self, strategy: ProductUpdateStrategy) -> None:
        self._product_update_strategy = strategy

    def update_quality(self, item: Item) -> Item:
        return self._product_update_strategy.update_quality(item)

