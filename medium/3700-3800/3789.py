"""
Minimum Cost to Acquire Required Items.

Даны 5 целых чисел: cost1, cost2, costBoth, need1, need2. Доступно 3 типа
предметов. Первый тип стоит cost1 и покрывает 1 единицу потребности из need1.
Второй тип стоит cost2 и покрывает 1 единицу потребности из need2. Третий тип
стоит costBoth и покрывает по одной единице потребности из need1 и need2.
Необходимо найти минимальную стоимость предметов, чтобы покрыть потребности
need1 и need2, при этом допускается взять больше предметов, чем нужно.

Если costBoth <= cost1 + cost2, то min(need1, need2) выгоднее покрыть
предметами третьего типа, то есть получаем costBoth * min(need1, need2).
В ином случае, это было бы (cost1 + cost2) * min(need1, need2), что больше.
Остаток потребности закрывается либо предметами 3-го типа, либо предметами
нужного номерного типа, если их стоимость меньше, чем costBoth. Если суммарная
стоимость одного предмета 1-го типа и одного предмета 2-го типа меньше
costBoth, то берем только предметы 1-го и 2-го типов.

Лучшее решение: 0 ms (100.00%), 19.07 Mb (97.89%)
#math
"""


class Solution:

    def minimumCost(
        self,
        cost1: int,
        cost2: int,
        costBoth: int,
        need1: int,
        need2: int,
    ) -> int:
        if costBoth > cost1 + cost2:
            return cost1 * need1 + cost2 * need2
        minBoth = min(need1, need2)
        return (
            costBoth * minBoth
            + (need1 - minBoth) * min(costBoth, cost1)
            + (need2 - minBoth) * min(costBoth, cost2)
        )
