from dataclasses import dataclass
from itertools import product

test_buttons = "[9] [*9] [/2] [1->9] [oct] [bksp]"


@dataclass
class Button:
    raw: str
    button_type: str
    number: int = 0
    number_2: int = 0


def parse_buttons(input: str) -> list[Button]:
    raw_buttons = input.split()
    buttons = []
    for raw_button in raw_buttons:
        if raw_button[1:-1].isnumeric():
            buttons.append(Button(raw_button, "number", int(raw_button[1:-1])))
        elif raw_button[1] == "*":
            buttons.append(Button(raw_button, "multiply", int(raw_button[2:-1])))
        elif raw_button[1] == "/":
            buttons.append(Button(raw_button, "divide", int(raw_button[2:-1])))
        elif raw_button.find("->") != -1:
            a, b = raw_button.split("->")
            buttons.append(Button(raw_button, "replace", int(a[1:]), int(b[:-1])))
        elif raw_button == "[oct]":
            buttons.append(Button(raw_button, "oct"))
        elif raw_button == "[bksp]":
            buttons.append(Button(raw_button, "backspace"))
        else:
            raise ValueError(raw_button)

    return buttons


def apply_button(button: Button, value: int) -> int:
    if button.button_type == "number":
        value = int(str(value) + str(button.number))
    elif button.button_type == "multiply":
        value *= button.number
    elif button.button_type == "divide":
        value //= button.number
    elif button.button_type == "replace":
        value = int(str(value).replace(str(button.number), str(button.number_2)))
    elif button.button_type == "oct":
        value = int(oct(value)[2:])
    elif button.button_type == "backspace":
        if len(str(value)) == 1:
            value = 0
        else:
            value = int(str(value)[:-1])

    return value


def compute_combinations(buttons: list[Button]) -> set[int]:
    outputs = set()
    for length in [1, 2, 3]:
        for combo in product(buttons, repeat=length):
            value = 0
            for step in combo:
                value = apply_button(step, value)

            outputs.add(value)
    return outputs


def process_buttons(raw_buttons: str) -> int:
    buttons = parse_buttons(raw_buttons)
    outputs = compute_combinations(buttons)

    return sum(outputs)


def compute_unlimited_combinations(buttons: list[Button]) -> set[int]:
    inputs = [0]
    outputs = {0}

    while inputs:
        value = inputs.pop()
        for b in buttons:
            new_value = apply_button(b, value)
            if new_value in outputs or new_value > 9999:
                continue
            inputs.append(new_value)
            outputs.add(new_value)

    return outputs


def process_unlimited_buttons(raw_buttons: str) -> int:
    buttons = parse_buttons(raw_buttons)
    outputs = compute_unlimited_combinations(buttons)

    return sum(outputs)


assert process_buttons(test_buttons) == 4268

with open("05_input") as f:
    raw_buttons = f.read()

assert process_buttons(raw_buttons) == 29137

assert process_unlimited_buttons(test_buttons) == 35332647

assert process_unlimited_buttons(raw_buttons) == 39690633
