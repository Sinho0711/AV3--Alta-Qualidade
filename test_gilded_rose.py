# -*- coding: utf-8 -*-

from gilded_rose import GildedRose, Item


def update_item(name, sell_in, quality):
    item = Item(name, sell_in, quality)
    GildedRose([item]).update_quality()
    return item


def test_common_item_decreases_quality_and_sell_in():
    item = update_item("foo", 10, 20)

    assert item.sell_in == 9
    assert item.quality == 19


def test_common_item_decreases_quality_twice_after_sell_date():
    item = update_item("foo", 0, 20)

    assert item.sell_in == -1
    assert item.quality == 18


def test_quality_never_goes_below_zero():
    item = update_item("foo", 10, 0)

    assert item.sell_in == 9
    assert item.quality == 0


def test_aged_brie_increases_quality():
    item = update_item("Aged Brie", 10, 20)

    assert item.sell_in == 9
    assert item.quality == 21


def test_aged_brie_increases_quality_twice_after_sell_date():
    item = update_item("Aged Brie", 0, 20)

    assert item.sell_in == -1
    assert item.quality == 22


def test_quality_never_goes_above_50():
    item = update_item("Aged Brie", 10, 50)

    assert item.sell_in == 9
    assert item.quality == 50


def test_sulfuras_never_changes():
    item = update_item("Sulfuras, Hand of Ragnaros", 10, 80)

    assert item.sell_in == 10
    assert item.quality == 80


def test_backstage_pass_increases_by_one_when_more_than_10_days():
    item = update_item("Backstage passes to a TAFKAL80ETC concert", 15, 20)

    assert item.sell_in == 14
    assert item.quality == 21


def test_backstage_pass_increases_by_two_when_10_days_or_less():
    item = update_item("Backstage passes to a TAFKAL80ETC concert", 10, 20)

    assert item.sell_in == 9
    assert item.quality == 22


def test_backstage_pass_increases_by_three_when_5_days_or_less():
    item = update_item("Backstage passes to a TAFKAL80ETC concert", 5, 20)

    assert item.sell_in == 4
    assert item.quality == 23


def test_backstage_pass_quality_drops_to_zero_after_concert():
    item = update_item("Backstage passes to a TAFKAL80ETC concert", 0, 20)

    assert item.sell_in == -1
    assert item.quality == 0


def test_conjured_item_decreases_quality_twice_as_fast():
    item = update_item("Conjured Mana Cake", 10, 20)

    assert item.sell_in == 9
    assert item.quality == 18


def test_conjured_item_decreases_quality_four_points_after_sell_date():
    item = update_item("Conjured Mana Cake", 0, 20)

    assert item.sell_in == -1
    assert item.quality == 16


def test_conjured_quality_never_goes_below_zero():
    item = update_item("Conjured Mana Cake", 10, 1)

    assert item.sell_in == 9
    assert item.quality == 0

"""Testes adicionais"""
def test_backstage_pass_increases_by_two_when_exactly_10_days():
    item = update_item("Backstage passes to a TAFKAL80ETC concert", 10, 20)
    
    assert item.quality == 22  # +2


def test_backstage_pass_increases_by_three_when_exactly_5_days():
    item = update_item("Backstage passes to a TAFKAL80ETC concert", 5, 20)
    
    assert item.quality == 23  # +3


def test_backstage_pass_increases_by_three_when_1_day():
    item = update_item("Backstage passes to a TAFKAL80ETC concert", 1, 20)
    
    assert item.quality == 23  # +3   


def test_sulfuras_with_negative_sell_in():
    item = update_item("Sulfuras, Hand of Ragnaros", -5, 80)
    
    assert item.sell_in == -5
    assert item.quality == 80


def test_common_item_with_very_old_sell_date():
    item = update_item("foo", -10, 20)
    
    assert item.sell_in == -11
    assert item.quality == 18  


def test_common_item_quality_drops_to_zero_from_one_before_expiry():
    item = update_item("foo", 10, 1)

    assert item.sell_in == 9
    assert item.quality == 0


def test_common_item_quality_drops_to_zero_from_one_after_expiry():
    item = update_item("foo", 0, 1)

    assert item.sell_in == -1
    assert item.quality == 0
    

def test_backstage_pass_quality_caps_at_50_when_near_limit():
    item = update_item("Backstage passes to a TAFKAL80ETC concert", 5, 49)

    assert item.sell_in == 4
    assert item.quality == 50


def test_conjured_item_quality_drops_to_zero_from_two_before_expiry():
    item = update_item("Conjured Mana Cake", 10, 2)

    assert item.sell_in == 9
    assert item.quality == 0


def test_conjured_item_quality_drops_to_zero_from_three_after_expiry():
    item = update_item("Conjured Mana Cake", 0, 3)

    assert item.sell_in == -1
    assert item.quality == 0


def test_sulfuras_remains_unchanged_with_negative_sell_in():
    item = update_item("Sulfuras, Hand of Ragnaros", -5, 80)

    assert item.sell_in == -5
    assert item.quality == 80