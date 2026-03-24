import datetime

with open('system.log', 'a') as f:
    f.write(f'System started at {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n')
print("System OK.")
