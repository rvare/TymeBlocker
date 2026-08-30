from pathlib import Path
import re

class Item:
    def __init__(self, num: int, item_info: str):
        (time_amount, item_name) = tuple(item_info.split(' ', 1))
        self._num = num
        self._item_name = item_name
        
        self._hours = 0
        self._minutes = 0
        tmp = ""
        for c in time_amount:
            match c:
                case 'h':
                    self._hours = int(tmp)
                    tmp = ""
                case 'm':
                    self._minutes = int(tmp)
                    tmp = ""
                case c if re.fullmatch(r"[0-9]", c):
                    tmp += c
        self._total_minutes = (self._hours * 60) + self._minutes

    def get_total_minutes(self):
        return self._total_minutes

    def __str__(self):
        return f"{self._num}. {self._hours}h{self._minutes}m  {self._item_name}"

if __name__ == '__main__':
    input_str = ""
    counter = 1
    items = []
    tally = 0
    max_time_str = None

    max_time_str = input("How much time are you working today? (Ex: 1h30m): ")

    tmp = ""
    max_time_minutes = 0
    for c in max_time_str:
        match c:
            case 'h':
                max_time_minutes += int(tmp) * 60
                tmp = ""
            case 'm':
                max_time_minutes += int(tmp)
                tmp = ""
            case c if re.fullmatch(r"[0-9]", c):
                tmp += c

    while tally != max_time_minutes and (input_str := input(f"{counter}. ")):
        time_str = input_str.split(' ')[0]
        if 'h' not in time_str and 'm' not in time_str:
            print(f"WRONG syntax: {input_str}. Need 'h' for hours and 'm' for minutes")
            continue
        item = Item(counter, input_str)
        counter += 1
        items.append(item)
        tally += item.get_total_minutes()
    
    print("- - -")
    for item in items:
        print(f"{item}")
    
    timeblock_plan_file = Path.home() / "timeblock.md"
    with open(timeblock_plan_file, "w", encoding="utf-8") as f:
        f.write("# Time Block Plan\n\n")
        for item in items:
            f.write(f"{item}\n")
