#!/usr/bin/python3
import time

if __name__ == '__main__':
  print("Migration in progress: ", end='', flush=True)
  for i in range(30):
    print('.', end='', flush=True)
    time.sleep(1)
  print()
  print("Migration complete")
