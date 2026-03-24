import datetime

x = 1 / 0
with open('system.log', 'a') as f:
    f.write(f'System started at {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]}\n')
print("System OK.")
