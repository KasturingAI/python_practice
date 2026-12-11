from threading import Thread, Lock, current_thread
import time
counter = 0
curr_lock = Lock()
def run_simulate():
    global counter
    with curr_lock:
        print(f'Current counter = {counter} aquired by {current_thread().name}')
        time.sleep(1)
        counter+=1
        print(f'Counter value is incremented to {counter} by {current_thread().name}')
    print(f'Lock released by {current_thread().name}')

def processing_background():
    while True:
        print('This is a non-crtical procesing and shouldn\'t prevent the appliation from shutting down')

def procesing_normal():
    print('Completed processing for the entire application')

if __name__ == '__main__':
    worker_threads = []
    for _ in range(0,5):
        thread = Thread(target=run_simulate)
        thread.start()
        worker_threads.append(thread)
    for t in worker_threads:
        t.join()
    procesing_normal()
    health_check_thread = Thread(target=processing_background,daemon=True)
    health_check_thread.start()

