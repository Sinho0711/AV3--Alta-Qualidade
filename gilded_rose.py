# -*- coding: utf-8 -*-

class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            updater = ItemUpdaterFactory.get_updater(item)
            updater.update()


class ItemUpdaterFactory:

    @staticmethod
    def get_updater(item):
        if item.name == "Aged Brie":
            return AgedBrieUpdater(item)

        if item.name == "Backstage passes to a TAFKAL80ETC concert":
            return BackstagePassUpdater(item)

        if item.name == "Sulfuras, Hand of Ragnaros":
            return SulfurasUpdater(item)

        if item.name.startswith("Conjured"):
            return ConjuredItemUpdater(item)

        return CommonItemUpdater(item)


class BaseItemUpdater:

    MAX_QUALITY = 50
    MIN_QUALITY = 0

    def __init__(self, item):
        self.item = item

    def update(self):
        self.update_quality()
        self.update_sell_in()
        self.update_expired_quality()

    def update_quality(self):
        raise NotImplementedError

    def update_sell_in(self):
        self.item.sell_in -= 1

    def update_expired_quality(self):
        if self.item.sell_in < 0:
            self.decrease_quality()

    def increase_quality(self, amount=1):
        self.item.quality = min(self.MAX_QUALITY, self.item.quality + amount)

    def decrease_quality(self, amount=1):
        self.item.quality = max(self.MIN_QUALITY, self.item.quality - amount)


class CommonItemUpdater(BaseItemUpdater):

    def update_quality(self):
        self.decrease_quality()


class AgedBrieUpdater(BaseItemUpdater):

    def update_quality(self):
        self.increase_quality()

    def update_expired_quality(self):
        if self.item.sell_in < 0:
            self.increase_quality()


class BackstagePassUpdater(BaseItemUpdater):

    def update_quality(self):
        if self.item.sell_in <= 0:
            self.item.quality = 0
            return

        self.increase_quality()

        if self.item.sell_in < 11:
            self.increase_quality()

        if self.item.sell_in < 6:
            self.increase_quality()

    def update_expired_quality(self):
        if self.item.sell_in < 0:
            self.item.quality = 0


class SulfurasUpdater(BaseItemUpdater):

    def update(self):
        pass


class ConjuredItemUpdater(BaseItemUpdater):

    def update_quality(self):
        self.decrease_quality(2)

    def update_expired_quality(self):
        if self.item.sell_in < 0:
            self.decrease_quality(2)


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)