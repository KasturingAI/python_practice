import datetime
from datetime import timedelta


class DateRange:

    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        current = datetime.datetime.strptime(self.current,'%Y-%m-%d')
        self.current = datetime.datetime.strftime(current + timedelta(days=1),'%Y-%m-%d')
        return current

if __name__ == '__main__':
    date_range_itr = DateRange('2026-12-01','2026-12-09')
    print(f'#Range Iterator {date_range_itr}')
    try:
        while True:
            print(f'#Date is {next(date_range_itr)}')
    except StopIteration:
        print('#Completed')