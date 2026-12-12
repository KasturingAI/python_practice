import time
from threading import Thread, current_thread, Event

stop_event=  Event()

def operational_task():
    while not stop_event.is_set():
        print(f'{current_thread().name} is operating....')
        if stop_event.wait(timeout=1):
            print(f'{current_thread().name} is interrupted to wait..')
            break
    print('processing Completed...')


if __name__ == '__main__':
    thread = Thread(target=operational_task)
    thread.start()
    time.sleep(3)
    print('This is clean-up')
    time.sleep(2)
    time.sleep(5)
    print('Threaded Halted 1')
    stop_event.set() ## Once the set is flag to True, the thread execution stops. Enabling by using clear() won't resumes the thread execution



