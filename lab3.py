import time


class MooreMachine:
    def __init__(self):
        self.state = "S0"

        self.transitions = {
            "S0": {
                "card": "S1",
                "pin_ok": "S4",
                "pin_bad": "S4",
                "withdraw": "S4",
                "cash_taken": "S4",
                "cancel": "S0"
            },
            "S1": {
                "card": "S4",
                "pin_ok": "S2",
                "pin_bad": "S4",
                "withdraw": "S4",
                "cash_taken": "S4",
                "cancel": "S0"
            },
            "S2": {
                "card": "S4",
                "pin_ok": "S4",
                "pin_bad": "S4",
                "withdraw": "S3",
                "cash_taken": "S4",
                "cancel": "S0"
            },
            "S3": {
                "card": "S4",
                "pin_ok": "S4",
                "pin_bad": "S4",
                "withdraw": "S4",
                "cash_taken": "S0",
                "cancel": "S0"
            },
            "S4": {
                "card": "S4",
                "pin_ok": "S4",
                "pin_bad": "S4",
                "withdraw": "S4",
                "cash_taken": "S4",
                "cancel": "S4"
            }
        }

        self.outputs = {
            "S0": "Вставьте карту",
            "S1": "Введите PIN-код",
            "S2": "Выберите операцию",
            "S3": "Выдача наличных",
            "S4": "Ошибка"
        }

    def process(self, input_event):
        self.state = self.transitions[self.state].get(input_event, "S4")
        return self.get_output()

    def get_output(self):
        return self.outputs[self.state]


class MealyMachine:
    def __init__(self):
        self.state = "S0"

        self.transitions = {
            "S0": {
                "card": ("S1", "Введите PIN-код"),
                "cancel": ("S0", "Ожидание карты")
            },
            "S1": {
                "pin_ok": ("S2", "PIN-код принят"),
                "pin_bad": ("S4", "Неверный PIN-код"),
                "cancel": ("S0", "Операция отменена")
            },
            "S2": {
                "withdraw": ("S3", "Подготовка выдачи наличных"),
                "cancel": ("S0", "Операция отменена")
            },
            "S3": {
                "cash_taken": ("S0", "Заберите карту")
            },
            "S4": {}
        }

    def process(self, input_event):
        transition = self.transitions.get(self.state, {}).get(input_event)

        if transition is None:
            self.state = "S4"
            return "Ошибка"

        self.state, output = transition
        return output


def compare_performance():
    N = 10000
    events = ["card", "pin_ok", "withdraw", "cash_taken"]

    moore = MooreMachine()
    start = time.perf_counter()

    for _ in range(N):
        for event in events:
            moore.process(event)

    moore_time = time.perf_counter() - start

    mealy = MealyMachine()
    start = time.perf_counter()

    for _ in range(N):
        for event in events:
            mealy.process(event)

    mealy_time = time.perf_counter() - start

    print("\n\nСравнение скорости работы")
    print(f"Количество повторений: {N}")
    print(f"Автомат Мура: {moore_time:.6f} секунды")
    print(f"Автомат Мили: {mealy_time:.6f} секунды")


# Машина Тьюринга:
# C - карта вставлена
# P - правильный пин
# X - неправильный рин
# W - выбрано снятие наличных
# T - деньги забраны
# _ - пустая ячейка
# R - вправо
# L - влево
# S - остановка

def turing_machine(input_string):
    tape = list(input_string) + ["_"]
    head = 0
    state = "q0"

    rules = {
        ("q0", "C"): ("q1", "C", "R"),
        ("q1", "P"): ("q2", "P", "R"),
        ("q1", "X"): ("qE", "X", "R"),
        ("q2", "W"): ("q3", "W", "R"),
        ("q3", "T"): ("q0", "T", "R"),
        ("q0", "_"): ("qH", "_", "S")
    }

    print(f"\nНачальная лента: {''.join(tape)}")

    while state not in ("qE", "qH"):

        if head >= len(tape):
            tape.append("_")

        if head < 0:
            tape.insert(0, "_")
            head = 0

        symbol = tape[head]
        rule = rules.get((state, symbol))

        if rule is None:
            state = "qE"
            break

        new_state, new_symbol, direction = rule

        tape[head] = new_symbol
        state = new_state

        if direction == "R":
            head += 1
        elif direction == "L":
            head -= 1
        elif direction == "S":
            break

    print(f"Конечная лента: {''.join(tape)}")
    print(f"Конечное состояние: {state}")

    if state == "qH":
        print("Операция успешно завершена")
    else:
        print("Ошибка обработки событий")

    return state


def main():
    print("Автомат Мура:\n")
    moore = MooreMachine()

    print("Событие:-", "Начальное состояние:", moore.state, "Выход:", moore.get_output())

    for event in ["card", "pin_ok", "withdraw", "cash_taken"]:
        output = moore.process(event)
        print(f"Событие: {event:10} Состояние: {moore.state:2} Выход: {output}")

    print("\n\nАвтомат Мили:\n")
    mealy = MealyMachine()

    for event in ["card", "pin_ok", "withdraw", "cash_taken"]:
        output = mealy.process(event)
        print(f"Событие: {event:10} Состояние: {mealy.state:2} Выход: {output}")

    compare_performance()

    print("\n\nМашина Тьюринга (успешная операция):")
    turing_machine("CPWT")

    print("\n\nМашина Тьюринаг (неверный пин):")
    turing_machine("CXWT")


if __name__ == "__main__":
    main()
