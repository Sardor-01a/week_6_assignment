
def get_daily_temp_swing(weather_day_tuple):
    max_t = weather_day_tuple[1]
    min_t = weather_day_tuple[2]
    return max_t - min_t



def find_day_with_largest_swing(weather_data):
    largest_swing = -1
    best_date = ""

    for day in weather_data:
        swing = day[1] - day[2]

        if swing > largest_swing:
            largest_swing = swing
            best_date = day[0]

    return best_date




def  count_days_above_precip(weather_data, threshold):
    data_list = []
    threshold = []
    caunt = 0

    for day in weather_data:
        precipitation = day[3]

        if precipitation > threshold:
            caunt = caunt + 1

    return caunt

def get_monthly_summary(weather_data):
    
    
    months = []

    for day in weather_data:
        date = day[0]         
        month = date[0:7]   
        max_temp = day[1]
        precip = day[3] 

    monthly_summary = []
  
    months.sort() 

    for i in months:
        month_str = i[0]
        total_max = i[1]
        days_count = i[2]
        total_precip = i[3]

        avg_max = total_max / days_count  
    monthly_summary.append((month_str, avg_max, total_precip))

    return monthly_summary


def analyze_weather(weather_data):
    day_largest_swing = find_day_with_largest_swing(weather_data)
    days_heavy_rain = count_days_above_precip(weather_data,)
    summary = get_monthly_summary(weather_data)

    final_result = (day_largest_swing, days_heavy_rain, summary)
    return final_result

weather_data = [
    ('2023-10-01', 22, 10, 5.5),   # Swing: 12
    ('2023-10-02', 25, 11, 0.0),   # Swing: 14
    ('2023-10-03', 24, 15, 12.0),  # Swing: 9
    ('2023-11-01', 18, 7, 2.5),    # Swing: 11
    ('2023-11-02', 15, 6, 15.5),   # Swing: 9
    ('2023-11-03', 16, 9, 8.0)    # Swing: 7
]

print(analyze_weather(weather_data))