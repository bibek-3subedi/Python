#Use with to manage a resource via a context manager
import contextlib

with contextlib.nullcontext("resource") as r:
  print("Using", r)

#It ensures setup and cleanup logic (__enter__ / __exit__) happen automatically, simplifying resource management and exception handling.

#Create and use a custom context manager class
class MyCtx:
  def __enter__(self):
    print("Enter")
    return "res"
  def __exit__(self, exc_type, exc, tb):
    print("Exit")

with MyCtx() as res:
  print("Using", res)


#Use multiple context managers in one statement
import contextlib

with contextlib.nullcontext("A") as a, contextlib.nullcontext("B") as b:
  print(a, b)


