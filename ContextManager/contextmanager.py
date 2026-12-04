'''A context manager in Python manages setup and cleanup actions around a block of code using the with statement.
 Cleanup runs automatically when the block exits—even if an exception occurs—making it ideal for files, 
 locks, database connections, and temporary state changes.'''

#Basic Usage (with Statement)

with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Hello, context manager!")
# file.closed is automatically True here


#Class-Based Context Manager
'''Implement __enter__ (runs on entry; its return value binds to as target) and __exit__ (runs on exit).'''
import time


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {elapsed:.4f}s")
        # Return True to suppress the exception, or False/None to let it propagate
        return False


with Timer():
    total = sum(range(1_000_000))


#Generator-Based Context Manager 
'''or simpler cases, decorate a generator function with contextlib.contextmanager. 
Code before yield is setup; code after yield (inside finally) is cleanup.'''

from contextlib import contextmanager


@contextmanager
def managed_resource(name: str):
    print(f"Acquiring {name}")
    try:
        yield name.upper()
    finally:
        print(f"Releasing {name}")


with managed_resource("db_pool") as resource:
    print(f"Using {resource}")


#Useful Built-in Utilities (contextlib)

import os
from contextlib import suppress

with suppress(FileNotFoundError):
    os.remove("temporary_file.tmp")

'''contextlib.suppress(*exceptions): Ignores specific exceptions cleanly without a try/except/pass block.

contextlib.ExitStack: Dynamically enters and manages a variable number of context managers.

contextlib.asynccontextmanager: Creates asynchronous context managers used with async with (__aenter__ and __aexit__).'''