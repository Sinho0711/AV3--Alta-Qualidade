# Evidências de Execução dos Testes

## 1. Objetivo

Este documento apresenta as evidências de execução dos testes automatizados do projeto Gilded Rose após a refatoração do código legado.

## Testes Automatizados - 
# utilizando pytest
# Comando utilizado - python -m pytest -v   
                                                                                                       
tests/test_gilded_rose.py::test_common_item_decreases_quality_and_sell_in PASSED                                           [  6%]
tests/test_gilded_rose.py::test_common_item_decreases_quality_twice_after_sell_date PASSED                                 [ 13%]
tests/test_gilded_rose.py::test_quality_never_goes_below_zero PASSED                                                       [ 20%]
tests/test_gilded_rose.py::test_aged_brie_increases_quality PASSED                                                         [ 26%]
tests/test_gilded_rose.py::test_aged_brie_increases_quality_twice_after_sell_date PASSED                                   [ 33%]
tests/test_gilded_rose.py::test_quality_never_goes_above_50 PASSED                                                         [ 40%]
tests/test_gilded_rose.py::test_sulfuras_never_changes PASSED                                                              [ 46%]
tests/test_gilded_rose.py::test_backstage_pass_increases_by_one_when_more_than_10_days PASSED                              [ 53%]
tests/test_gilded_rose.py::test_backstage_pass_increases_by_two_when_10_days_or_less PASSED                                [ 60%]
tests/test_gilded_rose.py::test_backstage_pass_increases_by_three_when_5_days_or_less PASSED                               [ 66%]
tests/test_gilded_rose.py::test_backstage_pass_quality_drops_to_zero_after_concert PASSED                                  [ 73%]
tests/test_gilded_rose.py::test_conjured_item_decreases_quality_twice_as_fast PASSED                                       [ 80%]
tests/test_gilded_rose.py::test_conjured_item_decreases_quality_four_points_after_sell_date PASSED                         [ 86%]
tests/test_gilded_rose.py::test_conjured_quality_never_goes_below_zero PASSED                                              [ 93%]
tests/test_gilded_rose_approvals.py::test_gilded_rose_approvals PASSED 

# utilizando coverage
# Comando utilizado -  python -m pytest --cov=gilded_rose --cov-report=term-missing -v
plugins: approvaltests-18.0.5, cov-7.1.0
collected 15 items                                                                                                               

tests/test_gilded_rose.py::test_common_item_decreases_quality_and_sell_in PASSED                                           [  6%]
tests/test_gilded_rose.py::test_common_item_decreases_quality_twice_after_sell_date PASSED                                 [ 13%]
tests/test_gilded_rose.py::test_quality_never_goes_below_zero PASSED                                                       [ 20%]
tests/test_gilded_rose.py::test_aged_brie_increases_quality PASSED                                                         [ 26%]
tests/test_gilded_rose.py::test_aged_brie_increases_quality_twice_after_sell_date PASSED                                   [ 33%]
tests/test_gilded_rose.py::test_quality_never_goes_above_50 PASSED                                                         [ 40%]
tests/test_gilded_rose.py::test_sulfuras_never_changes PASSED                                                              [ 46%]
tests/test_gilded_rose.py::test_backstage_pass_increases_by_one_when_more_than_10_days PASSED                              [ 53%]
tests/test_gilded_rose.py::test_backstage_pass_increases_by_two_when_10_days_or_less PASSED                                [ 60%]
tests/test_gilded_rose.py::test_backstage_pass_increases_by_three_when_5_days_or_less PASSED                               [ 66%]
tests/test_gilded_rose.py::test_backstage_pass_quality_drops_to_zero_after_concert PASSED                                  [ 73%]
tests/test_gilded_rose.py::test_conjured_item_decreases_quality_twice_as_fast PASSED                                       [ 80%]
tests/test_gilded_rose.py::test_conjured_item_decreases_quality_four_points_after_sell_date PASSED                         [ 86%]
tests/test_gilded_rose.py::test_conjured_quality_never_goes_below_zero PASSED                                              [ 93%]
tests/test_gilded_rose_approvals.py::test_gilded_rose_approvals PASSED                                                     [100%]

======================================================== tests coverage =========================================================
________________________________________ coverage: platform win32, python 3.13.4-final-0 ________________________________________

Name             Stmts   Miss  Cover   Missing
----------------------------------------------
gilded_rose.py      77      1    99%   47
----------------------------------------------
TOTAL               77      1    99%

## 2. Comparação antes e depois

Antes da refatoração, o código concentrava todas as regras de negócio em um único método, com excesso de condicionais aninhadas e baixa legibilidade.

Após a refatoração, as regras foram separadas por tipo de item, mantendo o comportamento dos itens existentes e adicionando a regra dos itens Conjured.

A preservação do comportamento foi validada por testes automatizados e pelo Approval Test, que compara a saída gerada pelo sistema com uma saída previamente aprovada.