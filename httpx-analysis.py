import re
import sys

pattern = r"\[[\d,\s]+\]"
http_status_code = sys.argv[2]
results = []

def analyze_logs():
    if len(sys.argv) < 3:
        print('Hey, specify two arguments to run')
        return
    file_path = sys.argv[1]

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                result = re.search(pattern,line)
                if result:
                    status_code = result.group()
                    if http_status_code in status_code:
                        results.append(line)
                else:
                    print('Not found')
            write_result(results)
    except FileNotFoundError:
        print('File not found.')
    except Exception as e:
        print(f'Error {e}')
        
def write_result(result):
    with open('result.txt', 'w', encoding='utf-8') as f:
        f.writelines(result)



if __name__ == '__main__':
    analyze_logs()