import os

LINE = "Sorry I'm late: my alarm snoozed itself, the bus left early out of spite, and I chose the wrong trousers three times."

def main():
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w', encoding='utf-8').write(LINE + '\n')

if __name__ == '__main__':
    main()
