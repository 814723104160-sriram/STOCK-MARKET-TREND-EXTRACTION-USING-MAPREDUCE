from mrjob.job import MRJob
from mrjob.step import MRStep

class StockTrend(MRJob):

    def mapper(self, _, line):
        try:
            # CSV Format: Date,Open,High,Low,Close,Volume,Symbol
            date, op, high, low, close, volume, symbol = line.split(',')
            yield symbol, (float(high), float(low), float(close))
        except:
            pass  # Ignore invalid rows

    def reducer(self, symbol, values):
        total_close = 0
        count = 0
        max_high = float('-inf')
        min_low = float('inf')

        for high, low, close in values:
            max_high = max(max_high, high)
            min_low = min(min_low, low)
            total_close += close
            count += 1

        avg_close = total_close / count if count else 0

        yield symbol, {
            'Average Close Price': round(avg_close, 2),
            'Highest Price': max_high,
            'Lowest Price': min_low
        }

if __name__ == '__main__':
    StockTrend.run()
