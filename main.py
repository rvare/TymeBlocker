# TymeBlocker Copyright 2026 Richard Varela (rvare)

from pathlib import Path
from re import fullmatch

def parse_hours_minutes(raw_time_str: str) -> (int, int):
    """Helper function used to parse user input strings with hours and minutes in them."""
    hours: int = 0
    minutes: int = 0
    tmp: str = ""
    for c in raw_time_str:
        match c:
            case 'h':
                hours = int(tmp)
                tmp = ""
            case 'm':
                minutes = int(tmp)
                tmp = ""
            case c if fullmatch(r"[0-9]", c):
                tmp += c
    return (hours, minutes)

def validate_time(input_time: str) -> bool:
    """Used to validate user input for time."""
    return fullmatch(r"[0-9]h[0-9][0-9]m|[0-9]h|[0-9][0-9]m", input_time) != None

class Item:
    def __init__(self, num: int, item_info: str):
        (time_amount, item_name) = tuple(item_info.split(' ', 1))
        self._num: int = num
        self._item_name: str = item_name
        self._hours: int = 0
        self._minutes: int = 0
        (self._hours, self._minutes) = parse_hours_minutes(time_amount)
        self._total_minutes: int = (self._hours * 60) + self._minutes

    def get_total_minutes(self) -> int:
        """Gets the total minutes of the item."""
        return self._total_minutes

    def __str__(self):
        return f"{self._num}. {self._hours}h{self._minutes}m  {self._item_name}"

if __name__ == '__main__':
    input_str: str = ""
    counter: int = 1
    items: list[Item] = []
    tally: int = 0

    while max_time_str := input("How much time are you working today? (Ex: 1h30m): "):
        if validate_time(max_time_str):
            break
        else:
            print(f"WRONG syntax: {max_time_str}. Need 'h' for hours and 'm' for minutes")

    (hours, minutes) = parse_hours_minutes(max_time_str)
    max_time_minutes: int = (hours * 60) + minutes

    while tally != max_time_minutes and (input_str := input(f"{counter}. ")):
        space_index: int = input_str.index(' ')
        if not validate_time(input_str[0:space_index]):
            print(f"WRONG syntax: {input_str}. Need 'h' for hours and 'm' for minutes")
            continue
        item = Item(counter, input_str)
        counter += 1
        items.append(item)
        tally += item.get_total_minutes()
    
    timeblock_plan_file = Path.home() / "timeblock.md"
    with open(timeblock_plan_file, "w", encoding="utf-8") as plan_file:
        plan_file.write("# Time Block Plan\n\n")
        for item in items:
            plan_file.write(f"{item}\n")
        left_over_time: int = max_time_minutes - tally
        plan_file.write(f"\nTime left: {left_over_time // 60}h {left_over_time % 60}m")
    print("- - -\nTime blocking saved! Check your home directory for a timeblock.md file.")
