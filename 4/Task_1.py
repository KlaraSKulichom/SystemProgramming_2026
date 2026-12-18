def tempGrowthByMonth(filename):
    months = ['Январь','Февраль','Март','Апрель','Май','Июнь','Июль','Август','Сентябрь','Октябрь','Ноябрь','Декабрь']
    data = {}
    with open(filename) as f:
        for line in f:
            parts = line.split()
            if len(parts) == 3:
                m = int(parts[1][5:7])
                t = int(parts[2])
                data.setdefault(m, []).append(t)
    for m in range(1, 13):
        temps = data.get(m, [])
        count = sum(1 for i in range(1, len(temps)) if temps[i] > temps[i - 1])
        print(f"{months[m - 1]}: {count}")

tempGrowthByMonth('data_weather.txt')