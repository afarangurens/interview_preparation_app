"""
Seed script to populate the quiz database with Python interview questions.
Covers all key topics for EPAM Senior Python Developer interviews.
"""

import json
from models import init_db, SessionLocal, Topic, Question, CodingProblem

def seed_database():
    init_db()
    db = SessionLocal()

    # Clear existing data
    db.query(Question).delete()
    db.query(Topic).delete()
    db.commit()

    # Create Topics
    topics = [
        Topic(name="Python Internals", description="Memory management, interning, GIL, object model", icon="🧠"),
        Topic(name="Decorators", description="Decorators, closures, higher-order functions", icon="🎀"),
        Topic(name="Context Managers", description="with statement, __enter__/__exit__, contextlib", icon="🚪"),
        Topic(name="File I/O", description="File handling, text/binary, encodings, buffering", icon="📁"),
        Topic(name="Generators & Iterators", description="yield, itertools, lazy evaluation", icon="🔄"),
        Topic(name="OOP in Python", description="Classes, inheritance, MRO, descriptors, metaclasses", icon="🏗️"),
        Topic(name="Exceptions", description="Exception handling, custom exceptions, best practices", icon="⚠️"),
        Topic(name="Data Structures", description="Lists, dicts, sets, collections module", icon="📊"),
        Topic(name="Concurrency", description="Threading, multiprocessing, asyncio basics", icon="⚡"),
        Topic(name="Standard Library", description="functools, itertools, typing, dataclasses", icon="📚"),
        Topic(name="Memory & Scoping", description="LEGB rule, closures, variable capture, mutable defaults", icon="🔍"),
        Topic(name="Testing", description="pytest, unittest, mocking, fixtures", icon="🧪"),
    ]

    for topic in topics:
        db.add(topic)
    db.commit()

    # Get topic IDs
    topic_map = {t.name: t.id for t in db.query(Topic).all()}

    # Questions organized by topic
    questions = [
        # ============ Python Internals ============
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=2,
            question_text="What is the output of this code?",
            code_snippet="a = 256\nb = 256\nprint(a is b)\n\nc = 257\nd = 257\nprint(c is d)",
            option_a="True, True",
            option_b="True, False",
            option_c="False, False",
            option_d="False, True",
            correct_answer="b",
            explanation="Python interns (caches) small integers from -5 to 256. For 256, both a and b reference the same object. For 257, new objects are created each time, so 'is' returns False."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=2,
            question_text="What does the Global Interpreter Lock (GIL) do?",
            option_a="Prevents multiple Python processes from running",
            option_b="Ensures only one thread executes Python bytecode at a time",
            option_c="Locks global variables from modification",
            option_d="Protects against race conditions in all code",
            correct_answer="b",
            explanation="The GIL is a mutex that protects access to Python objects, preventing multiple threads from executing Python bytecode at the same time. This is why CPU-bound multithreaded Python code doesn't achieve true parallelism."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=3,
            question_text="What is the output?",
            code_snippet="a = ()\nb = ()\nprint(a is b)\n\nc = []\nd = []\nprint(c is d)",
            option_a="True, True",
            option_b="False, False",
            option_c="True, False",
            option_d="False, True",
            correct_answer="c",
            explanation="Empty tuples are immutable singletons in Python - there's only one empty tuple object. Empty lists are mutable, so each [] creates a new object."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=2,
            question_text="How does Python's garbage collection work?",
            option_a="Only uses reference counting",
            option_b="Only uses mark-and-sweep",
            option_c="Reference counting plus generational garbage collector for cycles",
            option_d="Manual memory management like C",
            correct_answer="c",
            explanation="Python uses reference counting as the primary mechanism, but also has a generational garbage collector to handle circular references that reference counting alone cannot detect."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=2,
            question_text="What is the output?",
            code_snippet='a = "hello"\nb = "hello"\nprint(a is b)\n\nc = "hello world"\nd = "hello world"\nprint(c is d)',
            option_a="True, True",
            option_b="True, False",
            option_c="False, False",
            option_d="False, True",
            correct_answer="a",
            explanation="Python interns string literals at compile time. Both simple strings and strings with spaces that are literals in the source code will be interned. However, dynamically created strings may not be interned."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=3,
            question_text="What is __slots__ used for?",
            option_a="To define class methods",
            option_b="To restrict attribute names and reduce memory usage",
            option_c="To create class constants",
            option_d="To enable multiple inheritance",
            correct_answer="b",
            explanation="__slots__ restricts the attributes that instances can have and eliminates the __dict__ overhead, significantly reducing memory usage for classes with many instances."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=2,
            question_text="What is the difference between 'is' and '==' in Python?",
            option_a="They are the same",
            option_b="'is' compares values, '==' compares identity",
            option_c="'is' compares identity (same object), '==' compares values (equality)",
            option_d="'is' is faster but less accurate",
            correct_answer="c",
            explanation="'is' checks if two references point to the exact same object in memory (identity). '==' checks if the values of two objects are equal (uses __eq__ method)."
        ),

        # ============ Decorators ============
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=2,
            question_text="What is the correct way to preserve the original function's metadata when writing a decorator?",
            option_a="Use @staticmethod",
            option_b="Use functools.wraps()",
            option_c="Use copy.copy()",
            option_d="Metadata is preserved automatically",
            correct_answer="b",
            explanation="functools.wraps() copies metadata (__name__, __doc__, __annotations__, etc.) from the wrapped function to the wrapper function, preserving introspection capabilities."
        ),
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=2,
            question_text="What does this decorator do?",
            code_snippet="def decorator(func):\n    def wrapper(*args, **kwargs):\n        return func(*args, **kwargs)\n    return wrapper",
            option_a="Caches function results",
            option_b="Logs function calls",
            option_c="Does nothing - just wraps the function",
            option_d="Times function execution",
            correct_answer="c",
            explanation="This is a basic 'pass-through' decorator. It wraps the function but doesn't add any functionality - it just calls the original function with its arguments."
        ),
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=3,
            question_text="How do you create a decorator that accepts arguments?",
            option_a="Add parameters to the wrapper function",
            option_b="Use a decorator factory (triple-nested functions)",
            option_c="Use global variables",
            option_d="It's not possible",
            correct_answer="b",
            explanation="A decorator factory is a function that returns a decorator. This requires three levels of nesting: outer function (takes decorator args), decorator function (takes the function), wrapper function (takes function args)."
        ),
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=2,
            question_text="What is the output?",
            code_snippet="def decorator(func):\n    print('Decorating')\n    def wrapper():\n        print('Before')\n        func()\n        print('After')\n    return wrapper\n\n@decorator\ndef hello():\n    print('Hello')\n\nprint('Starting')",
            option_a="Starting",
            option_b="Decorating, Starting",
            option_c="Starting, Decorating",
            option_d="Starting, Before, Hello, After",
            correct_answer="b",
            explanation="Decorators are applied at function definition time, not at call time. So 'Decorating' is printed when the @decorator line is processed, before 'Starting'."
        ),
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=2,
            question_text="What does @property do?",
            option_a="Makes an attribute read-only",
            option_b="Converts a method into a read-only attribute (getter)",
            option_c="Makes an attribute private",
            option_d="Caches the attribute value",
            correct_answer="b",
            explanation="@property turns a method into a 'getter' for a read-only attribute. You can use @name.setter to add a setter for write access."
        ),
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=3,
            question_text="What does this code output?",
            code_snippet="def dec1(func):\n    def wrapper():\n        return f'[1]{func()}[/1]'\n    return wrapper\n\ndef dec2(func):\n    def wrapper():\n        return f'[2]{func()}[/2]'\n    return wrapper\n\n@dec1\n@dec2\ndef hello():\n    return 'Hello'\n\nprint(hello())",
            option_a="[1][2]Hello[/2][/1]",
            option_b="[2][1]Hello[/1][/2]",
            option_c="[1]Hello[/1]",
            option_d="[2]Hello[/2]",
            correct_answer="a",
            explanation="Decorators are applied bottom-up. So @dec2 is applied first (wrapping hello), then @dec1 wraps the result. When called, dec1's wrapper runs first (adding [1]...[/1]), which calls dec2's wrapper (adding [2]...[/2] around Hello)."
        ),

        # ============ Context Managers ============
        Question(
            topic_id=topic_map["Context Managers"],
            difficulty=2,
            question_text="What methods must a class implement to be used as a context manager?",
            option_a="__init__ and __del__",
            option_b="__enter__ and __exit__",
            option_c="__start__ and __stop__",
            option_d="__open__ and __close__",
            correct_answer="b",
            explanation="Context managers must implement __enter__ (called when entering the 'with' block) and __exit__ (called when exiting, even if an exception occurs)."
        ),
        Question(
            topic_id=topic_map["Context Managers"],
            difficulty=2,
            question_text="What are the parameters of __exit__?",
            option_a="None",
            option_b="self only",
            option_c="self, exc_type, exc_val, exc_tb",
            option_d="self, error",
            correct_answer="c",
            explanation="__exit__ receives exception information: exc_type (exception class), exc_val (exception instance), exc_tb (traceback). If no exception, all three are None."
        ),
        Question(
            topic_id=topic_map["Context Managers"],
            difficulty=3,
            question_text="What happens if __exit__ returns True?",
            option_a="The exception is re-raised",
            option_b="The exception is suppressed",
            option_c="The program exits",
            option_d="Nothing special",
            correct_answer="b",
            explanation="If __exit__ returns a truthy value, the exception that triggered it is suppressed and execution continues after the 'with' block."
        ),
        Question(
            topic_id=topic_map["Context Managers"],
            difficulty=2,
            question_text="How can you create a context manager using a generator?",
            option_a="Use @contextlib.contextmanager decorator",
            option_b="Use @generator decorator",
            option_c="Use yield inside __enter__",
            option_d="Not possible with generators",
            correct_answer="a",
            explanation="@contextlib.contextmanager lets you write a generator function as a context manager. Code before yield runs on __enter__, and code after yield runs on __exit__."
        ),
        Question(
            topic_id=topic_map["Context Managers"],
            difficulty=2,
            question_text="What is the output?",
            code_snippet="class CM:\n    def __enter__(self):\n        print('Enter')\n        return 'Value'\n    def __exit__(self, *args):\n        print('Exit')\n        return False\n\nwith CM() as x:\n    print(x)",
            option_a="Enter, Exit, Value",
            option_b="Enter, Value, Exit",
            option_c="Value, Enter, Exit",
            option_d="Enter, Exit",
            correct_answer="b",
            explanation="__enter__ runs first (prints 'Enter'), its return value is assigned to x ('Value'), then the block runs (prints 'Value'), finally __exit__ runs (prints 'Exit')."
        ),
        Question(
            topic_id=topic_map["Context Managers"],
            difficulty=3,
            question_text="What does contextlib.suppress do?",
            option_a="Suppresses all output",
            option_b="Suppresses specified exceptions without handling them",
            option_c="Suppresses warnings",
            option_d="Suppresses logging",
            correct_answer="b",
            explanation="contextlib.suppress(*exceptions) is a context manager that suppresses specified exceptions. Equivalent to try/except with pass."
        ),

        # ============ File I/O ============
        Question(
            topic_id=topic_map["File I/O"],
            difficulty=2,
            question_text="What is the difference between 'r' and 'rb' modes in open()?",
            option_a="'rb' is faster",
            option_b="'r' opens as text (str), 'rb' opens as binary (bytes)",
            option_c="'rb' is for reading backwards",
            option_d="No difference",
            correct_answer="b",
            explanation="'r' opens the file in text mode, returning str. 'rb' opens in binary mode, returning bytes. Text mode handles encoding/decoding and line ending conversion."
        ),
        Question(
            topic_id=topic_map["File I/O"],
            difficulty=2,
            question_text="What encoding does open() use by default on most systems?",
            option_a="ASCII",
            option_b="UTF-8 always",
            option_c="System default (locale.getpreferredencoding())",
            option_d="Latin-1",
            correct_answer="c",
            explanation="open() uses the system default encoding, which varies by platform. In Python 3.10+, you can use encoding='locale'. Best practice: always specify encoding explicitly."
        ),
        Question(
            topic_id=topic_map["File I/O"],
            difficulty=2,
            question_text="What does the 'w' mode do if the file exists?",
            option_a="Appends to the file",
            option_b="Raises an error",
            option_c="Truncates (empties) the file",
            option_d="Creates a backup",
            correct_answer="c",
            explanation="'w' mode truncates the file if it exists, deleting all contents. Use 'a' to append, or 'x' for exclusive creation (fails if file exists)."
        ),
        Question(
            topic_id=topic_map["File I/O"],
            difficulty=3,
            question_text="What is the purpose of buffering in file I/O?",
            option_a="To encrypt the data",
            option_b="To reduce the number of system calls by batching read/writes",
            option_c="To compress the data",
            option_d="To validate the data",
            correct_answer="b",
            explanation="Buffering reduces expensive system calls by collecting data in memory before writing to disk (or reading larger chunks than requested). This significantly improves performance."
        ),
        Question(
            topic_id=topic_map["File I/O"],
            difficulty=2,
            question_text="How do you read a file line by line efficiently?",
            option_a="file.readlines() then loop",
            option_b="Loop over the file object directly",
            option_c="file.read().split('\\n')",
            option_d="Read character by character",
            correct_answer="b",
            explanation="Iterating directly over a file object reads one line at a time without loading the entire file into memory. readlines() loads everything at once."
        ),
        Question(
            topic_id=topic_map["File I/O"],
            difficulty=2,
            question_text="What does file.seek(0) do?",
            option_a="Closes the file",
            option_b="Moves the file pointer to the beginning",
            option_c="Reads the first byte",
            option_d="Deletes the file contents",
            correct_answer="b",
            explanation="seek(0) moves the file pointer to position 0 (the beginning). This is useful when you need to re-read a file after already reading it."
        ),

        # ============ Generators & Iterators ============
        Question(
            topic_id=topic_map["Generators & Iterators"],
            difficulty=2,
            question_text="What is the difference between a generator and a list?",
            option_a="No difference",
            option_b="Generators store all values in memory, lists don't",
            option_c="Generators produce values lazily on demand, saving memory",
            option_d="Lists are faster",
            correct_answer="c",
            explanation="Generators produce values one at a time (lazy evaluation) rather than storing all values in memory. This is crucial for processing large datasets or infinite sequences."
        ),
        Question(
            topic_id=topic_map["Generators & Iterators"],
            difficulty=2,
            question_text="What makes a function a generator?",
            option_a="Using the @generator decorator",
            option_b="Using the yield keyword",
            option_c="Returning a list",
            option_d="Using the return keyword",
            correct_answer="b",
            explanation="Any function containing the yield keyword becomes a generator function. When called, it returns a generator object instead of executing the function body immediately."
        ),
        Question(
            topic_id=topic_map["Generators & Iterators"],
            difficulty=3,
            question_text="What is the output?",
            code_snippet="def gen():\n    yield 1\n    yield 2\n    return 3\n\ng = gen()\nprint(next(g))\nprint(next(g))\nprint(next(g))",
            option_a="1, 2, 3",
            option_b="1, 2, StopIteration with value 3",
            option_c="1, 2, None",
            option_d="Error: generators can't use return",
            correct_answer="b",
            explanation="After yielding 1 and 2, the third next() raises StopIteration. The return value (3) is attached to the exception as its value attribute."
        ),
        Question(
            topic_id=topic_map["Generators & Iterators"],
            difficulty=2,
            question_text="What does 'yield from' do?",
            option_a="Yields a single value",
            option_b="Delegates to a sub-generator, yielding all its values",
            option_c="Creates a new generator",
            option_d="Imports from another module",
            correct_answer="b",
            explanation="'yield from iterable' delegates to a sub-iterator, yielding each of its values. It also handles proper exception propagation and .send()/.throw() for generator coroutines."
        ),
        Question(
            topic_id=topic_map["Generators & Iterators"],
            difficulty=2,
            question_text="What methods must an iterator implement?",
            option_a="__iter__ only",
            option_b="__next__ only",
            option_c="__iter__ and __next__",
            option_d="__get__ and __set__",
            correct_answer="c",
            explanation="An iterator must implement __iter__ (returns self) and __next__ (returns next value or raises StopIteration). An iterable only needs __iter__ (returns an iterator)."
        ),
        Question(
            topic_id=topic_map["Generators & Iterators"],
            difficulty=2,
            question_text="What is a generator expression?",
            option_a="A list comprehension",
            option_b="A comprehension syntax that creates a generator: (x for x in range(10))",
            option_c="A lambda function",
            option_d="A function with yield",
            correct_answer="b",
            explanation="Generator expressions use parentheses instead of brackets: (x*2 for x in range(10)). They create generators without needing to define a function."
        ),

        # ============ OOP in Python ============
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=2,
            question_text="What is the Method Resolution Order (MRO)?",
            option_a="The order in which methods are executed",
            option_b="The order in which classes are searched for a method",
            option_c="The order in which classes are imported",
            option_d="The order in which decorators are applied",
            correct_answer="b",
            explanation="MRO determines the order in which base classes are searched when looking for a method. Python uses C3 linearization algorithm. View it with ClassName.__mro__ or ClassName.mro()."
        ),
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=2,
            question_text="What does super() do?",
            option_a="Returns the parent class",
            option_b="Returns a proxy object that delegates method calls to the parent class in the MRO",
            option_c="Creates a new instance",
            option_d="Makes a method static",
            correct_answer="b",
            explanation="super() returns a proxy object that delegates method calls to a parent or sibling class according to the MRO. It's essential for cooperative multiple inheritance."
        ),
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=3,
            question_text="What is a metaclass?",
            option_a="A class that inherits from another class",
            option_b="A class whose instances are classes (the 'class of a class')",
            option_c="A private class",
            option_d="A class with only class methods",
            correct_answer="b",
            explanation="A metaclass is the class of a class. Just as an object is an instance of a class, a class is an instance of a metaclass. The default metaclass is 'type'."
        ),
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=2,
            question_text="What is the difference between @staticmethod and @classmethod?",
            option_a="No difference",
            option_b="@staticmethod receives cls, @classmethod receives nothing",
            option_c="@classmethod receives cls as first argument, @staticmethod receives nothing",
            option_d="@staticmethod can't access class attributes",
            correct_answer="c",
            explanation="@classmethod receives the class (cls) as the first argument and can access class attributes. @staticmethod receives no implicit arguments and is essentially a regular function namespaced to the class."
        ),
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=3,
            question_text="What is a descriptor?",
            option_a="A type of comment",
            option_b="An object that defines __get__, __set__, or __delete__ to customize attribute access",
            option_c="A way to describe classes",
            option_d="A documentation string",
            correct_answer="b",
            explanation="Descriptors are objects that define any of __get__, __set__, __delete__ methods. They customize attribute access when assigned as class attributes. Properties, methods, and staticmethod are all descriptors."
        ),
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=2,
            question_text="What is the output?",
            code_snippet="class A:\n    x = 1\n\nclass B(A):\n    pass\n\nB.x = 2\nprint(A.x, B.x)",
            option_a="2, 2",
            option_b="1, 1",
            option_c="1, 2",
            option_d="Error",
            correct_answer="c",
            explanation="Setting B.x creates a new class attribute on B, shadowing the inherited A.x. A.x remains unchanged because class attributes are not shared references."
        ),

        # ============ Exceptions ============
        Question(
            topic_id=topic_map["Exceptions"],
            difficulty=2,
            question_text="What is the correct order for exception handlers?",
            option_a="Most general to most specific",
            option_b="Most specific to most general",
            option_c="Order doesn't matter",
            option_d="Alphabetical order",
            correct_answer="b",
            explanation="More specific exceptions must come before general ones. Python uses the first matching handler. If ValueError comes after Exception, ValueError would never be caught by its own handler."
        ),
        Question(
            topic_id=topic_map["Exceptions"],
            difficulty=2,
            question_text="What does 'raise from' do?",
            option_a="Raises multiple exceptions",
            option_b="Sets the __cause__ of an exception for explicit chaining",
            option_c="Re-raises the current exception",
            option_d="Raises an exception from a file",
            correct_answer="b",
            explanation="'raise X from Y' sets X.__cause__ = Y, indicating Y directly caused X. This creates an explicit exception chain that appears in tracebacks."
        ),
        Question(
            topic_id=topic_map["Exceptions"],
            difficulty=2,
            question_text="When does the 'else' clause in try/except run?",
            option_a="When an exception occurs",
            option_b="When no exception occurs",
            option_c="Always",
            option_d="When finally doesn't exist",
            correct_answer="b",
            explanation="The 'else' clause runs only if no exception was raised in the 'try' block. It's useful for code that should run only on success but shouldn't be protected by the try."
        ),
        Question(
            topic_id=topic_map["Exceptions"],
            difficulty=2,
            question_text="When does the 'finally' clause run?",
            option_a="Only when an exception occurs",
            option_b="Only when no exception occurs",
            option_c="Always, regardless of exceptions",
            option_d="Only if else runs",
            correct_answer="c",
            explanation="'finally' always runs: after the try block, after an exception handler, even after return statements. It's for cleanup that must happen no matter what."
        ),
        Question(
            topic_id=topic_map["Exceptions"],
            difficulty=3,
            question_text="What is the output?",
            code_snippet="def f():\n    try:\n        return 1\n    finally:\n        return 2\n\nprint(f())",
            option_a="1",
            option_b="2",
            option_c="(1, 2)",
            option_d="Error",
            correct_answer="b",
            explanation="The finally block always executes, even after a return. The return in finally replaces the return from try. This is why returning in finally is generally discouraged."
        ),
        Question(
            topic_id=topic_map["Exceptions"],
            difficulty=2,
            question_text="How do you create a custom exception?",
            option_a="def MyError(): pass",
            option_b="class MyError(Exception): pass",
            option_c="exception MyError: pass",
            option_d="error MyError(Exception)",
            correct_answer="b",
            explanation="Custom exceptions should inherit from Exception (or a more specific built-in exception). This ensures proper integration with Python's exception system."
        ),

        # ============ Data Structures ============
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=2,
            question_text="What is the average time complexity of dict lookup?",
            option_a="O(n)",
            option_b="O(log n)",
            option_c="O(1)",
            option_d="O(n log n)",
            correct_answer="c",
            explanation="Python dicts use hash tables, providing O(1) average case for lookup, insertion, and deletion. Worst case is O(n) due to hash collisions, but this is rare."
        ),
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=2,
            question_text="What is the difference between list and tuple?",
            option_a="No difference",
            option_b="Lists are mutable, tuples are immutable",
            option_c="Tuples are faster for all operations",
            option_d="Lists can only hold numbers",
            correct_answer="b",
            explanation="Lists are mutable (can be changed after creation), tuples are immutable. Tuples can be used as dict keys, are slightly more memory-efficient, and signal intent of fixed data."
        ),
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=2,
            question_text="What does collections.defaultdict do?",
            option_a="Creates a read-only dict",
            option_b="Returns a default value for missing keys instead of raising KeyError",
            option_c="Sorts the dict by default",
            option_d="Creates a dict with default key names",
            correct_answer="b",
            explanation="defaultdict takes a factory function. When accessing a missing key, it calls the factory to create a default value and stores it. Common: defaultdict(list), defaultdict(int)."
        ),
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=2,
            question_text="What is the output?",
            code_snippet="a = [1, 2, 3]\nb = a\nb.append(4)\nprint(a)",
            option_a="[1, 2, 3]",
            option_b="[1, 2, 3, 4]",
            option_c="[4, 1, 2, 3]",
            option_d="Error",
            correct_answer="b",
            explanation="b = a creates a reference to the same list object, not a copy. Changes through b affect a because they're the same object. Use a.copy() or a[:] for a shallow copy."
        ),
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=3,
            question_text="What is a frozenset?",
            option_a="A set that's stored in a freezer",
            option_b="An immutable set that can be used as a dict key",
            option_c="A set that can't be iterated",
            option_d="A set with frozen elements",
            correct_answer="b",
            explanation="frozenset is an immutable version of set. Because it's immutable and hashable, it can be used as a dictionary key or as an element of another set."
        ),
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=2,
            question_text="What is collections.Counter used for?",
            option_a="Counting loop iterations",
            option_b="Counting hashable objects (creating frequency dictionaries)",
            option_c="Creating numbered lists",
            option_d="Counting lines in a file",
            correct_answer="b",
            explanation="Counter is a dict subclass for counting hashable objects. Counter('abracadabra') gives {'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1}."
        ),

        # ============ Concurrency ============
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=2,
            question_text="When should you use threading vs multiprocessing in Python?",
            option_a="Always use threading",
            option_b="Threading for I/O-bound tasks, multiprocessing for CPU-bound tasks",
            option_c="Always use multiprocessing",
            option_d="They're interchangeable",
            correct_answer="b",
            explanation="Due to the GIL, threads can't achieve true parallelism for CPU-bound work. Use threading for I/O-bound tasks (network, disk) where the GIL is released. Use multiprocessing for CPU-bound work."
        ),
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=2,
            question_text="What is the purpose of asyncio?",
            option_a="To run code faster",
            option_b="To write concurrent code using async/await for I/O-bound operations",
            option_c="To replace multiprocessing",
            option_d="To create threads automatically",
            correct_answer="b",
            explanation="asyncio enables concurrent I/O-bound code using a single-threaded event loop. It uses coroutines (async/await) to handle many I/O operations efficiently without thread overhead."
        ),
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=3,
            question_text="What is a race condition?",
            option_a="A competition between threads to finish first",
            option_b="A bug where behavior depends on the timing/order of thread execution",
            option_c="A method to speed up code",
            option_d="A debugging technique",
            correct_answer="b",
            explanation="A race condition occurs when multiple threads access shared data and the result depends on execution timing. The outcome becomes non-deterministic. Use locks to prevent them."
        ),
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=2,
            question_text="What does 'await' do in async code?",
            option_a="Waits forever",
            option_b="Pauses the coroutine until the awaited operation completes, allowing other tasks to run",
            option_c="Creates a new thread",
            option_d="Cancels the operation",
            correct_answer="b",
            explanation="'await' suspends the current coroutine until the awaited coroutine completes. While suspended, the event loop can run other tasks. This is how asyncio achieves concurrency."
        ),
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=2,
            question_text="How do you share data safely between threads?",
            option_a="Just use global variables",
            option_b="Use threading.Lock or other synchronization primitives",
            option_c="Data is automatically safe between threads",
            option_d="Use separate files",
            correct_answer="b",
            explanation="Use Lock, RLock, Semaphore, or other synchronization primitives to protect shared data. Without synchronization, race conditions can corrupt data."
        ),

        # ============ Standard Library ============
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=2,
            question_text="What does functools.lru_cache do?",
            option_a="Clears memory",
            option_b="Memoizes function results (caches return values)",
            option_c="Limits function calls",
            option_d="Creates a least recently used list",
            correct_answer="b",
            explanation="@lru_cache caches function results based on arguments. Repeated calls with the same arguments return the cached result. LRU = Least Recently Used eviction policy."
        ),
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=2,
            question_text="What is the purpose of typing module?",
            option_a="To make Python statically typed",
            option_b="To provide type hints for static analysis tools",
            option_c="To type text faster",
            option_d="To convert types automatically",
            correct_answer="b",
            explanation="The typing module provides type hints that help IDEs, linters, and type checkers (like mypy) catch errors. Python remains dynamically typed at runtime."
        ),
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=2,
            question_text="What does @dataclass provide?",
            option_a="Database connectivity",
            option_b="Automatic __init__, __repr__, __eq__ and more based on class attributes",
            option_c="Data validation",
            option_d="Data encryption",
            correct_answer="b",
            explanation="@dataclass automatically generates __init__, __repr__, __eq__, and optionally __hash__, __lt__, etc. based on annotated class attributes. Reduces boilerplate significantly."
        ),
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=2,
            question_text="What does itertools.chain do?",
            option_a="Creates a linked list",
            option_b="Combines multiple iterables into a single iterator",
            option_c="Creates a blockchain",
            option_d="Chains function calls",
            correct_answer="b",
            explanation="itertools.chain(*iterables) creates an iterator that returns elements from the first iterable until exhausted, then continues to the next, until all are exhausted."
        ),
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=3,
            question_text="What is functools.partial used for?",
            option_a="Partially executing a function",
            option_b="Creating a new function with some arguments pre-filled",
            option_c="Splitting a function into parts",
            option_d="Making functions run partially",
            correct_answer="b",
            explanation="partial(func, *args, **kwargs) returns a new callable with some arguments already filled in. Example: add5 = partial(add, 5) creates a function that adds 5 to its argument."
        ),
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=2,
            question_text="What is the difference between copy.copy() and copy.deepcopy()?",
            option_a="No difference",
            option_b="copy() creates a shallow copy, deepcopy() recursively copies all nested objects",
            option_c="deepcopy() is faster",
            option_d="copy() only works on lists",
            correct_answer="b",
            explanation="copy() creates a new object but references the same nested objects. deepcopy() recursively copies all nested objects, creating completely independent copies."
        ),

        # ============ NEW QUESTIONS FROM AI RESEARCH ============

        # Python Internals - Additional
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=3,
            question_text="In CPython, why does the following code behave differently for 'a' and 'b'?",
            code_snippet="a = 256\nb = 256\nprint(a is b)\n\nx = 257\ny = 257\nprint(x is y)",
            option_a="The 'is' operator checks for value equality, but integers above 256 are converted to floats internally.",
            option_b="CPython pre-allocates (interns) integer objects in the range [-5, 256]. x and y are outside this range and are created as distinct objects.",
            option_c="The peephole optimizer only interns integers defined within the same function scope.",
            option_d="Integers in Python are immutable, but 'is' only works for strings and singletons like None.",
            correct_answer="b",
            explanation="CPython maintains an array of integer objects for all integers between -5 and 256 (inclusive). When you create an int in that range, you actually get back a reference to the existing object. For 257, a new object is created each time (unless defined in the same line/block in some REPLs due to compiler optimizations), so their memory addresses (ids) differ."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=3,
            question_text="What is the primary memory-saving benefit of using __slots__ in a class definition?",
            code_snippet="class Point:\n    __slots__ = ('x', 'y')\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y",
            option_a="It compiles the class into a C struct, making attribute access 10x faster.",
            option_b="It prevents the creation of __dict__ and __weakref__ for each instance, storing attributes in a fixed-size array instead.",
            option_c="It allows the Python garbage collector to use reference counting more efficiently by ignoring these objects.",
            option_d="It automatically converts all numeric attributes into C-style primitives.",
            correct_answer="b",
            explanation="By default, every Python instance has a __dict__ (a hash table) to allow dynamic attribute assignment. This consumes significant memory. __slots__ tells Python not to use a dictionary, but to reserve space for a fixed set of attributes, significantly reducing memory overhead per object."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=3,
            question_text="What is 'String Interning' in CPython?",
            option_a="Converting strings to byte arrays for network transmission.",
            option_b="An optimization where CPython keeps only one copy of certain strings in memory to save space and speed up equality checks.",
            option_c="The process of translating Unicode to ASCII.",
            option_d="Storing strings in the CPU cache instead of RAM.",
            correct_answer="b",
            explanation="Interned strings can be compared using 'is' (pointer comparison) instead of '==' (character-by-character), which is O(1) vs O(n). Identifiers (variable names, keys) are automatically interned by CPython."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=3,
            question_text="How does CPython's Garbage Collector (GC) handle reference cycles (e.g., Object A points to B, and B points to A)?",
            option_a="Reference counting handles them automatically.",
            option_b="It doesn't; reference cycles lead to permanent memory leaks in Python.",
            option_c="A cyclic garbage collector periodically searches for unreachable groups of objects by tracking 'container' objects and their references.",
            option_d="The GIL prevents cycles from forming.",
            correct_answer="c",
            explanation="While reference counting handles 99% of cleanup, it fails for cycles because the count never reaches zero. CPython's 'gc' module implements a generational collector that specifically looks for these isolated islands of objects."
        ),

        # OOP in Python - Additional
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=3,
            question_text="In the context of the Descriptor Protocol, what is the difference between a 'Data Descriptor' and a 'Non-Data Descriptor' regarding attribute lookup priority?",
            option_a="There is no difference; descriptors always take precedence over instance dictionaries.",
            option_b="Non-data descriptors (only __get__) take precedence over the instance dictionary, while data descriptors (__set__ or __delete__) do not.",
            option_c="Data descriptors take precedence over the instance dictionary. If an instance dictionary has an entry with the same name as a non-data descriptor, the dictionary entry takes precedence.",
            option_d="Data descriptors can only be used with __slots__, while non-data descriptors require a __dict__.",
            correct_answer="c",
            explanation="This is a crucial part of Python's lookup chain. If an object defines __set__ or __delete__, it is a data descriptor and overrides the instance dict. If it only defines __get__, the instance dict is checked first. This is why methods (non-data descriptors) can be overridden by instance attributes."
        ),
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=2,
            question_text="Given the following code involving multiple inheritance, what is the order of execution?",
            code_snippet="class A:\n    def go(self):\n        print('A')\n\nclass B(A):\n    def go(self):\n        super().go()\n        print('B')\n\nclass C(A):\n    def go(self):\n        super().go()\n        print('C')\n\nclass D(B, C):\n    def go(self):\n        super().go()\n        print('D')\n\nD().go()",
            option_a="A, B, C, D",
            option_b="A, C, B, D",
            option_c="D, B, C, A",
            option_d="Error: Method Resolution Order (MRO) conflict",
            correct_answer="b",
            explanation="Python uses C3 Linearization to determine MRO. For D, the MRO is [D, B, C, A, object]. When D calls super().go(), it goes to B. B's super().go() goes to C (not A!), and C's super().go() goes to A. The print statements happen after the super calls, resulting in A, then C, then B, then D."
        ),
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=3,
            question_text="What is a 'metaclass' in Python?",
            option_a="A class that inherits from multiple parent classes.",
            option_b="The class of a class; it defines how a class (an instance of the metaclass) behaves and is constructed.",
            option_c="A helper class used to implement the Decorator pattern.",
            option_d="A special type of class that cannot be instantiated.",
            correct_answer="b",
            explanation="In Python, classes are objects. Metaclasses are the 'blueprints' for these class objects. By default, 'type' is the metaclass. You can use metaclasses to automatically modify class attributes, register classes at creation time, or enforce interface constraints."
        ),
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=3,
            question_text="What does 'super()' return in Python 3?",
            option_a="The parent class of the current object.",
            option_b="A proxy object that delegates method calls to the next class in the MRO (Method Resolution Order).",
            option_c="A reference to the 'object' base class.",
            option_d="The __dict__ of the parent class.",
            correct_answer="b",
            explanation="super() is not just a link to the 'parent'. It uses the MRO of the instance that called the method to determine which class's method to execute next. This is critical for supporting cooperative multiple inheritance."
        ),

        # Decorators - Additional
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=2,
            question_text="Why is it considered best practice to use @functools.wraps(f) when writing a custom decorator?",
            code_snippet="import functools\n\ndef my_decorator(f):\n    @functools.wraps(f)\n    def wrapper(*args, **kwargs):\n        return f(*args, **kwargs)\n    return wrapper",
            option_a="It significantly improves the execution speed of the decorated function.",
            option_b="It ensures that the decorator can handle both synchronous and asynchronous functions automatically.",
            option_c="It copies the original function's metadata (like __name__, __doc__, and type hints) to the wrapper function.",
            option_d="It prevents the function from being garbage collected while the decorator is active.",
            correct_answer="c",
            explanation="Without @functools.wraps, the decorated function would appear to have the name 'wrapper' and lose its original docstring. This breaks introspection, documentation generators, and some IDE features. wraps() performs 'update_wrapper' to preserve the original identity."
        ),
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=3,
            question_text="How do you create a decorator that can take optional arguments?",
            code_snippet="@my_dec\ndef f1(): ...\n\n@my_dec(timeout=10)\ndef f2(): ...",
            option_a="Use a class-based decorator with __call__.",
            option_b="By using a decorator factory that checks if the first argument is a callable.",
            option_c="Decorators cannot take optional arguments in Python.",
            option_d="Use the 'functools.optional' decorator.",
            correct_answer="b",
            explanation="To support both @dec and @dec(args), the decorator must determine if it was called with the function to be decorated or with arguments. This usually involves a nested structure where the outer layer handles arguments and the inner layer handles the function."
        ),
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=3,
            question_text="Can a class be used as a decorator, and if so, what method must it implement?",
            option_a="No, only functions can be decorators.",
            option_b="Yes, it must implement __init__ and __call__.",
            option_c="Yes, it must implement __enter__ and __exit__.",
            option_d="Yes, but only if it inherits from 'abc.Decorator'.",
            correct_answer="b",
            explanation="When a class is used as a decorator, the instance is created via __init__ (receiving the function) and then called via __call__ when the decorated function is actually executed."
        ),

        # Concurrency - Additional
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=3,
            question_text="In a CPython environment, which scenario would benefit LEAST from using the 'threading' module?",
            option_a="A web scraper making multiple concurrent HTTP GET requests.",
            option_b="An application reading and writing large log files to a slow disk.",
            option_c="A mathematical script performing heavy matrix multiplications using pure Python loops.",
            option_d="A database-driven app waiting for responses from a remote PostgreSQL server.",
            correct_answer="c",
            explanation="The Global Interpreter Lock (GIL) prevents multiple native threads from executing Python bytecodes at once. Pure Python CPU-bound tasks (like loops) will execute serially even with threads. I/O-bound tasks (options A, B, D) benefit because the GIL is released during blocking I/O operations."
        ),
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=3,
            question_text="What is the result of running an 'async' function directly without an event loop?",
            code_snippet="async def add(a, b):\n    return a + b\n\nresult = add(1, 2)\nprint(result)",
            option_a="3",
            option_b="A coroutine object is printed, and a RuntimeWarning is issued.",
            option_c="A 'TypeError: async function cannot be called directly'",
            option_d="The function executes synchronously and returns 3.",
            correct_answer="b",
            explanation="Calling an 'async def' function creates a coroutine object but does not actually schedule it for execution. To get the result, it must be awaited within an event loop (e.g., via asyncio.run()). Python will warn you that the coroutine was never awaited."
        ),
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=3,
            question_text="How does the 'asyncio' event loop manage 'concurrency' if it runs in a single thread?",
            option_a="It uses time-slicing to switch between threads at the OS level.",
            option_b="It uses cooperative multitasking, where tasks 'yield' control back to the loop during I/O waits using 'await'.",
            option_c="It automatically spawns subprocesses for every await call.",
            option_d="It disables the GIL to allow multiple CPU-bound tasks to run.",
            correct_answer="b",
            explanation="Asyncio is based on a single-threaded loop that monitors sockets/file descriptors. When a task hits an 'await', it pauses and returns control to the loop. The loop then runs other tasks until the I/O for the first task is ready."
        ),
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=3,
            question_text="When using 'multiprocessing', why is it often necessary to protect the entry point with 'if __name__ == \"__main__\":'?",
            option_a="To prevent the script from running twice on the same CPU.",
            option_b="To avoid an infinite loop of process creation on platforms that use 'spawn' (like Windows) instead of 'fork'.",
            option_c="To ensure that global variables are shared across processes.",
            option_d="It is just a stylistic convention and not strictly required.",
            correct_answer="b",
            explanation="On Windows/macOS, new processes 'spawn' by importing the original script. If the creation of new processes is in the global scope, the child process will also try to create a child process, leading to a 'RuntimeError' or crash."
        ),

        # Context Managers - Additional
        Question(
            topic_id=topic_map["Context Managers"],
            difficulty=3,
            question_text="In a class-based context manager, how do you suppress an exception that occurs inside the 'with' block so it doesn't propagate further?",
            code_snippet="class MyContext:\n    def __enter__(self):\n        return self\n    def __exit__(self, exc_type, exc_val, exc_tb):\n        # Logic here\n        pass",
            option_a="Raise a StopIteration exception inside __exit__.",
            option_b="Return True from the __exit__ method.",
            option_c="Return None from the __exit__ method.",
            option_d="Call sys.exit(0) inside the __exit__ method.",
            correct_answer="b",
            explanation="If the __exit__ method returns a true value, the exception is suppressed, and execution continues with the statement immediately following the with-statement. If it returns False (or None), the exception is re-raised after __exit__ finishes."
        ),
        Question(
            topic_id=topic_map["Context Managers"],
            difficulty=3,
            question_text="When using @contextlib.contextmanager, what happens if an exception is raised inside the 'with' block but NOT caught inside the generator function?",
            code_snippet="from contextlib import contextmanager\n\n@contextmanager\ndef managed_resource():\n    print('Acquire')\n    yield\n    print('Release')\n\nwith managed_resource():\n    raise ValueError('Error')",
            option_a="The 'Release' print statement is still executed.",
            option_b="The exception is caught by the decorator and silenced.",
            option_c="The generator is suspended indefinitely.",
            option_d="The 'Release' print statement is NEVER executed because the exception is re-raised at the 'yield' point.",
            correct_answer="d",
            explanation="In a generator-based context manager, the exception is thrown back into the generator at the 'yield' point. If you don't wrap the 'yield' in a try...finally block, the code after 'yield' won't run. This is a common bug; always use try...finally in these decorators."
        ),
        Question(
            topic_id=topic_map["Context Managers"],
            difficulty=3,
            question_text="What is the primary use case for 'contextlib.ExitStack'?",
            option_a="Managing a fixed number of file descriptors to prevent leaks.",
            option_b="Managing a dynamic number of context managers or other cleanup logic whose quantity isn't known until runtime.",
            option_c="Implementing a LIFO stack for thread synchronization.",
            option_d="Combining multiple async context managers into a single awaitable.",
            correct_answer="b",
            explanation="ExitStack allows you to programmatically enter context managers. It's essential when you need to open an unpredictable number of files or resources simultaneously and ensure they are all closed correctly, even if one fails to open."
        ),

        # File I/O - Additional
        Question(
            topic_id=topic_map["File I/O"],
            difficulty=2,
            question_text="What does the 'newline' parameter in the open() function control when reading a file in text mode?",
            code_snippet="open('file.txt', mode='r', newline='')",
            option_a="It forces the file to be saved with a specific line ending (e.g., \\r\\n).",
            option_b="It enables 'universal newlines' mode, where \\r, \\n, and \\r\\n are all recognized and returned as \\n without translation.",
            option_c="It specifies the character used to split lines when using .read().",
            option_d="It determines the buffer size for line-by-line reading.",
            correct_answer="b",
            explanation="When newline is None (default), universal newlines are translated to \\n. When set to '', they are recognized but returned as they are in the file. This is crucial for cross-platform file processing where exact byte-for-byte line endings matter."
        ),
        Question(
            topic_id=topic_map["File I/O"],
            difficulty=3,
            question_text="Why might you use 'os.fsync(f.fileno())' instead of just 'f.close()' when writing critical data to disk?",
            option_a="f.close() does not actually flush the internal Python buffer.",
            option_b="f.close() flushes Python's buffers but doesn't guarantee the OS has actually written the data to the physical storage media.",
            option_c="os.fsync is required to unlock the file on Windows systems.",
            option_d="It is the only way to write to a binary file.",
            correct_answer="b",
            explanation="Python's f.flush() and f.close() push data to the OS's kernel buffer. However, the OS might delay the actual physical write for efficiency. os.fsync() forces the OS to write those buffers to disk, which is vital for preventing data loss during power failures."
        ),

        # Exceptions - Additional
        Question(
            topic_id=topic_map["Exceptions"],
            difficulty=3,
            question_text="What is the result of the 'from None' clause in an exception raise statement?",
            code_snippet="try:\n    int('abc')\nexcept ValueError as e:\n    raise RuntimeError('Calculation failed') from None",
            option_a="It prevents the RuntimeError from being raised.",
            option_b="It suppresses the display of the original ValueError traceback (exception chaining).",
            option_c="It forces the exception to be handled by the parent process.",
            option_d="It sets the __cause__ of the exception to the ValueError object.",
            correct_answer="b",
            explanation="By default, if you raise an exception inside an except block, Python displays the 'Direct cause' or 'During handling of...' traceback. Using 'from None' sets __suppress_context__ to True and __cause__ to None, resulting in a cleaner traceback for end-users."
        ),
        Question(
            topic_id=topic_map["Exceptions"],
            difficulty=2,
            question_text="In a try...except...else...finally block, when is the 'else' block executed?",
            option_a="Only if an exception was caught and handled.",
            option_b="Every time the try block is entered, regardless of exceptions.",
            option_c="Only if the try block finishes without raising any exception.",
            option_d="Only if the finally block fails to execute.",
            correct_answer="c",
            explanation="The 'else' block is useful for code that should run only if the 'try' suite didn't raise an exception. It helps avoid catching exceptions raised by the 'else' code itself (which would happen if that code was inside the 'try' block)."
        ),

        # Standard Library - Additional
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=2,
            question_text="What is the difference between 'enum.Enum' and 'enum.IntEnum'?",
            option_a="Enum is for strings; IntEnum is for integers.",
            option_b="IntEnum members can be compared directly to integers and are subclasses of int, while Enum members are not.",
            option_c="IntEnum is faster because it uses C-level integers.",
            option_d="Enum allows duplicate values, whereas IntEnum requires unique values.",
            correct_answer="b",
            explanation="IntEnum is a subclass of int. This allows IntEnum members to be used anywhere an integer is expected (like array indices), which is useful for backwards compatibility. A regular Enum member is not an integer and comparison with an integer will return False."
        ),
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=3,
            question_text="Which 'itertools' function would you use to create a generator that yields a sliding window of elements from an iterable?",
            code_snippet="Example: [1, 2, 3, 4] -> (1, 2), (2, 3), (3, 4)",
            option_a="itertools.chain()",
            option_b="itertools.accumulate()",
            option_c="itertools.islice(iterable, start, stop, step)",
            option_d="itertools.pairwise() (Python 3.10+)",
            correct_answer="d",
            explanation="itertools.pairwise() was introduced in Python 3.10 to specifically handle the common pattern of overlapping pairs. For older versions, one would use zip(it, islice(it, 1, None))."
        ),

        # Data Structures - Additional
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=2,
            question_text="Which of the following operations on a standard Python list has a time complexity of O(n)?",
            option_a="list.append(x)",
            option_b="list.pop() (removing the last element)",
            option_c="list.insert(0, x)",
            option_d="len(list)",
            correct_answer="c",
            explanation="Python lists are implemented as dynamic arrays. Inserting at the beginning (index 0) requires shifting all existing elements one position to the right, which takes linear time O(n). Append and pop (from end) are amortized O(1), and len() is O(1) because the size is stored in the object header."
        ),
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=3,
            question_text="Why must keys in a Python dictionary be hashable, and what makes an object hashable?",
            option_a="To save memory; an object is hashable if it is a subclass of 'object'.",
            option_b="To allow O(1) lookups; an object is hashable if it has a __hash__ method and a __eq__ method, and its hash value never changes during its lifetime.",
            option_c="To ensure thread safety; only immutable objects are hashable.",
            option_d="Because dictionaries are implemented as binary search trees.",
            correct_answer="b",
            explanation="A hashable object must have a consistent hash value so that it can be placed in a specific 'bucket' in the hash table. If the value changes (like a list), the dictionary would 'lose' the key because the hash would no longer point to the correct bucket."
        ),
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=3,
            question_text="What is the difference between 'copy.copy()' and 'copy.deepcopy()' when applied to a nested list?",
            code_snippet="import copy\noriginal = [[1, 2], [3, 4]]\nshallow = copy.copy(original)\ndeep = copy.deepcopy(original)",
            option_a="There is no difference for lists.",
            option_b="copy() creates a new outer list but shares the inner list objects; deepcopy() recursively creates new copies of all nested objects.",
            option_c="copy() is only for dictionaries; deepcopy() is for lists.",
            option_d="deepcopy() uses more CPU but the same amount of memory.",
            correct_answer="b",
            explanation="A shallow copy constructs a new compound object and then inserts references into it to the objects found in the original. A deep copy constructs a new compound object and then, recursively, inserts copies into it of the objects found in the original."
        ),

        # Generators & Iterators - Additional
        Question(
            topic_id=topic_map["Generators & Iterators"],
            difficulty=3,
            question_text="What does the 'yield from' expression primarily accomplish in a generator?",
            option_a="It converts a standard function into a generator without using the yield keyword.",
            option_b="It provides a shortcut for 'for item in iterable: yield item' and establishes a transparent bidirectional pipe between the caller and the sub-generator.",
            option_c="It allows a generator to yield values from a different thread to avoid GIL contention.",
            option_d="It is used exclusively to handle exceptions in asynchronous context managers.",
            correct_answer="b",
            explanation="Introduced in PEP 380, 'yield from' does more than just iterate. It delegates all operations (next, send, throw, close) to the sub-generator, allowing for refactoring of generators into smaller components while maintaining the correct flow of data and exceptions."
        ),
        Question(
            topic_id=topic_map["Generators & Iterators"],
            difficulty=2,
            question_text="What is the key difference between a list comprehension and a generator expression?",
            code_snippet="list_comp = [x*x for x in range(10)]\ngen_exp = (x*x for x in range(10))",
            option_a="List comprehensions are faster for all sizes of data.",
            option_b="List comprehensions build the entire list in memory immediately; generator expressions yield items one by one (lazy evaluation).",
            option_c="Generator expressions can be indexed like lists.",
            option_d="There is no difference; they are just different syntax.",
            correct_answer="b",
            explanation="Generator expressions are memory-efficient because they don't store the whole result set. They are ideal for processing large datasets or streams where you only need to look at one item at a time."
        ),
        Question(
            topic_id=topic_map["Generators & Iterators"],
            difficulty=3,
            question_text="What happens when you call 'next()' on a generator that has already reached its end?",
            option_a="It returns None.",
            option_b="It restarts from the beginning.",
            option_c="It raises a StopIteration exception.",
            option_d="It hangs the program.",
            correct_answer="c",
            explanation="The iterator protocol dictates that once an iterator is exhausted, further calls to next() must raise StopIteration. This exception is caught internally by 'for' loops to stop iteration."
        ),

        # ============ Memory & Scoping (NEW TOPIC) ============
        Question(
            topic_id=topic_map["Memory & Scoping"],
            difficulty=2,
            question_text="What is the output of the following code and why?",
            code_snippet="def append_to(element, to=[]):\n    to.append(element)\n    return to\n\nmy_list = append_to(12)\nprint(append_to(13))",
            option_a="[13]",
            option_b="[12, 13]",
            option_c="Error: to is not defined",
            option_d="[12]",
            correct_answer="b",
            explanation="Default arguments in Python are evaluated once at function definition time, not every time the function is called. The list 'to' is a persistent object stored in the function's __defaults__ attribute. Successive calls mutate the same object."
        ),
        Question(
            topic_id=topic_map["Memory & Scoping"],
            difficulty=3,
            question_text="What is a 'closure' in Python and what is stored in the __closure__ attribute?",
            code_snippet="def outer(x):\n    def inner():\n        print(x)\n    return inner",
            option_a="A closure is a lambda function; __closure__ stores the code object.",
            option_b="A closure is a function that 'remembers' the environment in which it was created. __closure__ contains a tuple of 'cell' objects holding the nonlocal variables.",
            option_c="A closure is a class with only one method.",
            option_d="A closure is a function that has been garbage collected.",
            correct_answer="b",
            explanation="When a nested function references a variable in its outer scope, that variable is 'captured'. Even after the outer function finishes, the inner function retains access to these variables via its __closure__ attribute."
        ),
        Question(
            topic_id=topic_map["Memory & Scoping"],
            difficulty=2,
            question_text="In the LEGB rule, what does each letter stand for regarding variable lookup?",
            option_a="List, Entry, Global, Binary",
            option_b="Local, Enclosed, Global, Built-in",
            option_c="Literal, External, Generic, Base",
            option_d="Loop, Error, Generator, Block",
            correct_answer="b",
            explanation="Python searches for names in this specific order: 1. Local (inside function), 2. Enclosing (in outer functions), 3. Global (module level), 4. Built-in (pre-defined Python names)."
        ),

        # ============ Testing (NEW TOPIC) ============
        Question(
            topic_id=topic_map["Testing"],
            difficulty=2,
            question_text="In pytest, what does the 'yield' keyword do inside a fixture?",
            code_snippet="@pytest.fixture\ndef db_connection():\n    db = connect()\n    yield db\n    db.close()",
            option_a="It allows the fixture to return multiple database connections.",
            option_b="It turns the fixture into a generator, where code after 'yield' serves as 'teardown' logic executed after the test finishes.",
            option_c="It makes the test run asynchronously.",
            option_d="It is a syntax error; fixtures must use 'return'.",
            correct_answer="b",
            explanation="The 'yield' fixture is the standard way to handle setup and teardown in pytest. The test receives the yielded value, and once the test (or scope) completes, execution resumes in the fixture to perform cleanup."
        ),
        Question(
            topic_id=topic_map["Testing"],
            difficulty=3,
            question_text="When using 'unittest.mock.patch', what happens if you patch a class in a module where it is ALREADY imported using 'from module import Class'?",
            option_a="The patch works correctly regardless of how it was imported.",
            option_b="The patch fails because you must patch the location where the class is used, not where it is defined.",
            option_c="It raises an ImportError.",
            option_d="You must use 'patch.object' instead of 'patch'.",
            correct_answer="b",
            explanation="This is the most common mocking pitfall. If 'module_a' does 'from module_b import MyClass', and you patch 'module_b.MyClass', 'module_a' still holds a reference to the original class. You must patch 'module_a.MyClass'."
        ),

        # ============ BATCH 2 - Additional AI-Researched Questions ============

        # Python Internals - Reference Counting
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=2,
            question_text="What does sys.getrefcount() return for a newly created integer that is immediately passed as an argument?",
            code_snippet="import sys\nx = 5\nprint(sys.getrefcount(x))",
            option_a="1",
            option_b="2",
            option_c="3 or higher",
            option_d="Unpredictable - depends on interpreter implementation",
            correct_answer="c",
            explanation="sys.getrefcount() itself increments the reference count by 1 (to pass it as an argument). The integer 5 gets: (1) the binding to variable x, (2) the argument to getrefcount(), (3) temporary reference inside getrefcount(). Note: small integers are cached, so their refcount may be even higher due to internal Python usage."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=3,
            question_text="Given a circular reference, what happens to memory if garbage collection is disabled?",
            code_snippet="import gc\ngc.disable()\n\nclass Node:\n    def __init__(self):\n        self.ref = self\n\nnode = Node()\ndel node",
            option_a="Memory is freed immediately when del is called",
            option_b="Memory is leaked because reference counting alone cannot handle cycles",
            option_c="Python automatically enables GC to clean it up",
            option_d="The object is freed when gc is re-enabled",
            correct_answer="b",
            explanation="Reference counting cannot detect cycles. When `node` is deleted, the reference count drops but doesn't reach zero (the instance references itself). Without the generational garbage collector running, this creates a memory leak. Only when gc.collect() is called or GC runs automatically will the cycle be detected and freed."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=2,
            question_text="What happens to the GIL during I/O operations in multithreaded Python code?",
            code_snippet="import threading\nimport time\n\ndef io_operation():\n    time.sleep(1)  # Simulates I/O\n    return 'done'\n\nthreads = [threading.Thread(target=io_operation) for _ in range(4)]\nfor t in threads: t.start()\nfor t in threads: t.join()",
            option_a="The GIL is held by the thread, blocking others from running",
            option_b="The GIL is released during I/O waits, allowing other threads to run",
            option_c="The GIL prevents all threads from executing concurrently",
            option_d="I/O operations bypass the GIL entirely",
            correct_answer="b",
            explanation="The Global Interpreter Lock (GIL) is released when a thread waits for I/O operations, allowing other threads to execute Python bytecode. This is why threading is effective for I/O-bound tasks. The 4 threads would complete in ~1 second (concurrent) rather than ~4 seconds (sequential)."
        ),
        Question(
            topic_id=topic_map["Python Internals"],
            difficulty=2,
            question_text="What is the primary advantage of using __slots__ in a class?",
            code_snippet="class WithSlots:\n    __slots__ = ['x', 'y']\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y",
            option_a="Faster attribute access only",
            option_b="Reduced memory overhead only",
            option_c="Prevention of adding new attributes only",
            option_d="All of the above: faster access, reduced memory, and attribute restriction",
            correct_answer="d",
            explanation="__slots__ provide three benefits: (1) Memory efficiency—no __dict__ per instance. (2) Faster attribute access—no dictionary lookup needed. (3) Attribute restrictions—cannot add new attributes beyond those defined. However, __slots__ complicate inheritance and don't work well with multiple inheritance."
        ),

        # Decorators - Additional
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=2,
            question_text="What is the correct order of function calls when chaining decorators?",
            code_snippet="def decorator_a(f):\n    def wrapper(*args, **kwargs):\n        print('A in')\n        result = f(*args, **kwargs)\n        print('A out')\n        return result\n    return wrapper\n\ndef decorator_b(f):\n    def wrapper(*args, **kwargs):\n        print('B in')\n        result = f(*args, **kwargs)\n        print('B out')\n        return result\n    return wrapper\n\n@decorator_a\n@decorator_b\ndef func():\n    print('func')\n\nfunc()",
            option_a="A in, B in, func, B out, A out",
            option_b="B in, A in, func, A out, B out",
            option_c="A in, func, A out, B in, B out",
            option_d="B in, func, B out, A in, A out",
            correct_answer="a",
            explanation="Decorators are applied bottom-up during definition but executed top-down during invocation. @decorator_a is the outermost wrapper, so it runs first. Internally, it calls decorator_b's wrapper, which calls func(). This stacking order is crucial for complex decorator chains."
        ),
        Question(
            topic_id=topic_map["Decorators"],
            difficulty=3,
            question_text="What is wrong with this decorator factory?",
            code_snippet="def repeat(times):\n    def decorator(f):\n        def wrapper(*args, **kwargs):\n            for _ in range(times):\n                f(*args, **kwargs)\n        return wrapper\n    return decorator\n\n@repeat(3)\ndef greet():\n    return 'Hello'\n\nresult = greet()\nprint(result)",
            option_a="times parameter is not accessible inside wrapper",
            option_b="The return value is discarded, making the function return None",
            option_c="The decorator doesn't use functools.wraps()",
            option_d="repeat() returns a decorator, not a function",
            correct_answer="b",
            explanation="The wrapper function calls f() 3 times but never returns anything—it implicitly returns None. Most uses expect the decorated function to return a value. The fix is to return the result of f(*args, **kwargs) on the last iteration. This is a common decorator bug."
        ),

        # OOP - Additional
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=2,
            question_text="What is a descriptor and how does __get__ differ from __set__?",
            code_snippet="class Descriptor:\n    def __get__(self, obj, objtype=None):\n        return 'get called'\n    \n    def __set__(self, obj, value):\n        print(f'set called with {value}')\n\nclass MyClass:\n    attr = Descriptor()\n\ninst = MyClass()\nprint(inst.attr)\ninst.attr = 42",
            option_a="__get__ is called on attribute access; __set__ is called on assignment",
            option_b="__get__ and __set__ are called in the same situation",
            option_c="__set__ is only called during class definition",
            option_d="__get__ controls the descriptor itself, __set__ controls the instance",
            correct_answer="a",
            explanation="Descriptors implement attribute access customization via __get__, __set__, and __delete__. A descriptor with both is a 'data descriptor' and takes precedence over instance __dict__. A descriptor with only __get__ is a 'non-data descriptor'. This is how @property, @classmethod, and @staticmethod work internally."
        ),
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=3,
            question_text="How does a metaclass control class creation?",
            code_snippet="class Meta(type):\n    def __new__(mcs, name, bases, dct):\n        print(f'Creating class {name}')\n        dct['from_meta'] = True\n        return super().__new__(mcs, name, bases, dct)\n\nclass MyClass(metaclass=Meta):\n    pass\n\nprint(MyClass.from_meta)",
            option_a="Metaclass.__new__ is called before class creation and can modify the class dict",
            option_b="Metaclass.__init__ creates the class after __new__",
            option_c="Metaclasses only control instantiation, not class creation",
            option_d="Metaclasses cannot modify class attributes",
            correct_answer="a",
            explanation="A metaclass is a class whose instances are classes. When a class is defined, its metaclass's __new__ method is called with (name, bases, dct), allowing you to inspect, modify, or reject the class definition. This enables advanced patterns like ORM auto-registration, attribute validation, and plugin systems."
        ),
        Question(
            topic_id=topic_map["OOP in Python"],
            difficulty=3,
            question_text="Why does super() work correctly in this multiple inheritance scenario?",
            code_snippet="class A:\n    def __init__(self):\n        super().__init__()\n        print('A')\n\nclass B:\n    def __init__(self):\n        super().__init__()\n        print('B')\n\nclass C(A, B):\n    def __init__(self):\n        super().__init__()\n        print('C')\n\nC()",
            option_a="Prints: C, A, B",
            option_b="Prints: B, A, C",
            option_c="Prints: A, B, C",
            option_d="Causes infinite recursion",
            correct_answer="b",
            explanation="The MRO for C is [C, A, B, object]. C.__init__ calls super() -> A. A.__init__ calls super() -> B (not object!). B.__init__ calls super() -> object. The prints happen after the super calls return, so: B first, then A, then C. This is cooperative multiple inheritance."
        ),

        # Exceptions - Additional
        Question(
            topic_id=topic_map["Exceptions"],
            difficulty=2,
            question_text="What is the difference between implicit and explicit exception chaining?",
            code_snippet="try:\n    try:\n        int('invalid')\n    except ValueError:\n        raise RuntimeError('conversion failed')\nexcept RuntimeError as e:\n    print(e.__cause__)   # Explicit\n    print(e.__context__) # Implicit",
            option_a="__cause__ is implicit, __context__ is explicit",
            option_b="__cause__ is explicit (raise from), __context__ is implicit (automatic)",
            option_c="Both are the same thing",
            option_d="Only one can be set at a time",
            correct_answer="b",
            explanation="Explicit chaining uses 'raise X from Y', setting __cause__. Implicit chaining happens automatically when an exception is raised during exception handling, setting __context__. The distinction helps debugging—__cause__ shows intentional relationships, __context__ shows accidental ones. 'raise X from None' suppresses context."
        ),
        Question(
            topic_id=topic_map["Exceptions"],
            difficulty=2,
            question_text="What is the correct way to handle multiple exception types with the same handler?",
            code_snippet="try:\n    result = int(input())\nexcept (ValueError, KeyError) as e:\n    print(f'Error: {e}')\nexcept Exception as e:\n    print(f'Unexpected: {e}')\nelse:\n    print(f'Success: {result}')\nfinally:\n    print('Cleanup')",
            option_a="Use a single except clause with a tuple of exception types",
            option_b="Use separate except clauses for each type only",
            option_c="Use isinstance() checks inside a single except clause",
            option_d="Multiple exception types cannot share a handler",
            correct_answer="a",
            explanation="You can catch multiple exception types with a single except clause using a tuple: except (ValueError, KeyError) as e. This is cleaner than multiple except clauses when they have the same handler. Specific exceptions should be caught before general ones."
        ),

        # Memory & Scoping - Additional
        Question(
            topic_id=topic_map["Memory & Scoping"],
            difficulty=2,
            question_text="What problem does this closure have?",
            code_snippet="functions = []\nfor i in range(3):\n    def func():\n        return i\n    functions.append(func)\n\nprint([f() for f in functions])",
            option_a="[0, 1, 2]",
            option_b="[2, 2, 2]",
            option_c="[None, None, None]",
            option_d="Error - i is not defined",
            correct_answer="b",
            explanation="This is the classic closure variable capture problem. All three functions capture a reference to the same variable i. By the time any function is called, the loop has finished and i=2. The fix is: def func(i=i): return i. This captures the value instead of the variable."
        ),
        Question(
            topic_id=topic_map["Memory & Scoping"],
            difficulty=2,
            question_text="What does the LEGB rule determine?",
            code_snippet="x = 'global'\n\ndef outer():\n    x = 'enclosing'\n    def inner():\n        x = 'local'\n        print(x)\n    return inner\n\nfunc = outer()\nfunc()",
            option_a="Prints: global",
            option_b="Prints: enclosing",
            option_c="Prints: local",
            option_d="Error - x is undefined",
            correct_answer="c",
            explanation="The LEGB rule determines variable scope resolution: Local, Enclosing, Global, Built-in. Python searches in this order and stops at the first match. In inner(), x is defined locally, so 'local' is printed. Understanding this is critical for closures and variable shadowing."
        ),

        # Data Structures - Additional
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=2,
            question_text="What does an Abstract Base Class enforce?",
            code_snippet="from abc import ABC, abstractmethod\n\nclass Shape(ABC):\n    @abstractmethod\n    def area(self):\n        pass\n\nshape = Shape()",
            option_a="Creates an instance normally",
            option_b="TypeError: Cannot instantiate abstract class Shape",
            option_c="Returns None for area()",
            option_d="Compiles but fails at runtime when area() is called",
            correct_answer="b",
            explanation="Abstract Base Classes (ABCs) with @abstractmethod decorators cannot be instantiated directly. Subclasses must override all abstract methods. This enforces an interface contract—useful for defining plugin systems or ensuring consistent APIs."
        ),
        Question(
            topic_id=topic_map["Data Structures"],
            difficulty=2,
            question_text="What does copy.copy() do for nested mutable objects?",
            code_snippet="import copy\noriginal = [[1, 2], [3, 4]]\nshallow = copy.copy(original)\noriginal[0][0] = 99\nprint(shallow)",
            option_a="[[1, 2], [3, 4]]",
            option_b="[[99, 2], [3, 4]]",
            option_c="[[99, 2], [99, 4]]",
            option_d="Error - cannot copy nested lists",
            correct_answer="b",
            explanation="copy.copy() creates a shallow copy—it copies the outer container but references the inner objects. Changes to nested objects are visible in both the original and the copy. For a truly independent copy, use copy.deepcopy()."
        ),

        # Concurrency - Additional
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=2,
            question_text="Why is multithreading ineffective for CPU-bound tasks in CPython?",
            code_snippet="import threading\n\ndef cpu_bound():\n    total = 0\n    for i in range(10000000):\n        total += i\n    return total\n\n# Multi-threaded execution\nt1 = threading.Thread(target=cpu_bound)\nt2 = threading.Thread(target=cpu_bound)\nt1.start(); t2.start()\nt1.join(); t2.join()",
            option_a="Threads share memory, causing conflicts",
            option_b="The GIL allows only one thread to execute Python bytecode at a time",
            option_c="Threads are not supported for computation",
            option_d="CPU-bound operations bypass the interpreter",
            correct_answer="b",
            explanation="The Global Interpreter Lock (GIL) ensures only one thread executes Python bytecode at any moment. For CPU-bound tasks, threads perform worse than single-threaded code due to context-switching overhead. Use multiprocessing for CPU-bound work."
        ),
        Question(
            topic_id=topic_map["Concurrency"],
            difficulty=2,
            question_text="What is the main advantage of asyncio over threading?",
            code_snippet="import asyncio\n\nasync def fetch(url):\n    await asyncio.sleep(1)  # Simulates I/O\n    return f'Data from {url}'\n\nasync def main():\n    tasks = [fetch(f'url{i}') for i in range(4)]\n    results = await asyncio.gather(*tasks)\n    return results",
            option_a="Asyncio is faster than threading for all tasks",
            option_b="Asyncio uses cooperative multitasking with less overhead than OS threads",
            option_c="Asyncio bypasses the GIL",
            option_d="Asyncio is simpler to use than threading",
            correct_answer="b",
            explanation="Asyncio uses cooperative multitasking (coroutines) instead of OS threads. Context switches happen at await points, not via the OS scheduler, reducing overhead. For I/O-bound work, asyncio often outperforms threading due to lower memory per coroutine and faster context switching."
        ),

        # Testing - Additional
        Question(
            topic_id=topic_map["Testing"],
            difficulty=2,
            question_text="What is the purpose of pytest fixtures?",
            code_snippet="import pytest\n\n@pytest.fixture\ndef user_data():\n    return {'name': 'Alice', 'age': 30}\n\ndef test_user(user_data):\n    assert user_data['name'] == 'Alice'\n    assert user_data['age'] == 30",
            option_a="Fixtures are test data containers only",
            option_b="Fixtures provide reusable setup/teardown and test data injection",
            option_c="Fixtures are just variables",
            option_d="Fixtures are a way to skip tests",
            correct_answer="b",
            explanation="Pytest fixtures provide reusable setup/teardown logic and test data. They can have function, module, session, or class scope. Fixtures support dependency injection—tests receive only the fixtures they need. This is more powerful than setUp/tearDown methods."
        ),
        Question(
            topic_id=topic_map["Testing"],
            difficulty=2,
            question_text="How does unittest.mock.patch work?",
            code_snippet="from unittest.mock import patch\n\ndef fetch_data(url):\n    return 'real data'\n\n@patch('__main__.fetch_data')\ndef test_with_mock(mock_fetch):\n    mock_fetch.return_value = 'mocked data'\n    result = fetch_data('http://example.com')\n    assert result == 'mocked data'\n    mock_fetch.assert_called_once_with('http://example.com')",
            option_a="patch temporarily replaces the function with a Mock object",
            option_b="patch creates a backup of the original function",
            option_c="patch logs all calls to the function",
            option_d="patch prevents the function from being called",
            correct_answer="a",
            explanation="unittest.mock.patch temporarily replaces a function/class with a Mock object for the duration of the test. You can set return_value, side_effect, and assert on call behavior. Patch must target the location where the object is used, not where it's defined."
        ),

        # Standard Library - Additional
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=2,
            question_text="What does functools.lru_cache do?",
            code_snippet="from functools import lru_cache\n\n@lru_cache(maxsize=128)\ndef fibonacci(n):\n    if n < 2:\n        return n\n    return fibonacci(n-1) + fibonacci(n-2)\n\nprint(fibonacci(100))",
            option_a="Logs function calls",
            option_b="Caches function return values based on arguments",
            option_c="Reduces the function's memory footprint",
            option_d="Makes the function thread-safe",
            correct_answer="b",
            explanation="functools.lru_cache (Least Recently Used cache) memoizes function results. For fibonacci(100), without caching it would make exponential recursive calls; with caching it's O(n). The maxsize parameter limits the cache. Be careful with unhashable arguments—they can't be cached."
        ),
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=2,
            question_text="What is the key difference between typing.List and collections.abc.Sequence?",
            code_snippet="from typing import List\nfrom collections.abc import Sequence\n\ndef process_list(items: List[int]) -> None:\n    pass\n\ndef process_sequence(items: Sequence[int]) -> None:\n    pass\n\nprocess_sequence([1, 2, 3])  # OK\nprocess_sequence((1, 2, 3))  # OK\nprocess_list((1, 2, 3))      # Type error",
            option_a="typing.List and Sequence work identically",
            option_b="typing.List accepts only lists; Sequence accepts any sequence-like object",
            option_c="Sequence is a runtime check; List is compile-time only",
            option_d="List is faster than Sequence",
            correct_answer="b",
            explanation="typing.List is specifically for lists. collections.abc.Sequence is an abstract base class matching any sequence-like object (list, tuple, str, etc.). For type hints, Sequence is more flexible and follows the Liskov Substitution Principle. Modern Python (3.9+) prefers list (lowercase) from builtins."
        ),
        Question(
            topic_id=topic_map["Standard Library"],
            difficulty=2,
            question_text="What does @dataclass do automatically?",
            code_snippet="from dataclasses import dataclass\n\n@dataclass\nclass Point:\n    x: int\n    y: int\n\np = Point(1, 2)\nprint(p)",
            option_a="<Point object at 0x...>",
            option_b="Point(x=1, y=2)",
            option_c="{'x': 1, 'y': 2}",
            option_d="Error - __init__ is not defined",
            correct_answer="b",
            explanation="The @dataclass decorator automatically generates __init__, __repr__, __eq__, and other dunder methods based on type annotations. You get a clean repr() output, equality comparison, and optional features like frozen=True (immutability), order=True (comparison operators)."
        ),

        # Context Managers - Additional
        Question(
            topic_id=topic_map["Context Managers"],
            difficulty=2,
            question_text="What is the correct signature and purpose of the __exit__ method?",
            code_snippet="class Manager:\n    def __enter__(self):\n        print('enter')\n        return self\n    \n    def __exit__(self, exc_type, exc_val, exc_tb):\n        print('exit')\n        return False\n\nwith Manager() as m:\n    print('inside')",
            option_a="__exit__ takes 3 parameters for exception info; returning True suppresses the exception",
            option_b="__exit__ takes 3 required parameters; returning True prevents cleanup",
            option_c="__exit__ has no required parameters except self",
            option_d="__exit__ is optional for context managers",
            correct_answer="a",
            explanation="The __exit__ method receives exc_type, exc_val, exc_tb when an exception occurs (all None if no exception). Returning True suppresses the exception (prevents re-raising); returning False or None allows it to propagate. This design allows context managers to handle cleanup whether an exception occurred or not."
        ),

        # Generators - Additional
        Question(
            topic_id=topic_map["Generators & Iterators"],
            difficulty=2,
            question_text="What is the difference between a generator and a list comprehension in terms of memory usage?",
            code_snippet="# List comprehension\nlist_result = [x**2 for x in range(1000000)]\n\n# Generator expression\ngen_result = (x**2 for x in range(1000000))",
            option_a="Both use the same amount of memory",
            option_b="List comprehension stores all values in memory; generator computes on-demand",
            option_c="Generator stores all values; list comprehension computes on-demand",
            option_d="Generators are stored on disk, lists in RAM",
            correct_answer="b",
            explanation="List comprehensions create the entire list in memory upfront, while generators compute values lazily only when requested via next(). For large datasets, generators are far more memory-efficient. However, lists allow random access and multiple iterations; generators can only be iterated once."
        ),
    ]

    for q in questions:
        db.add(q)

    db.commit()

    # ============ CODING PROBLEMS ============
    db.query(CodingProblem).delete()
    db.commit()

    coding_problems = [
        # ============ DECORATORS ============
        CodingProblem(
            topic="Decorators",
            difficulty=2,
            time_estimate=15,
            title="Retry Decorator with Configurable Attempts",
            description="""Implement a `retry` decorator that retries a function if it raises an exception.

The decorator should:
- Accept a `max_attempts` parameter (default: 3)
- Accept a `delay` parameter in seconds between retries (default: 1)
- Accept an optional `exceptions` parameter - tuple of exception types to catch (default: Exception)
- Raise the last exception if all retries fail
- Work with functions and preserve function metadata using functools.wraps""",
            starter_code='''import time
from functools import wraps

def retry(max_attempts=3, delay=1, exceptions=(Exception,)):
    """
    Decorator that retries a function on failure.

    Args:
        max_attempts: Maximum number of attempts (default: 3)
        delay: Seconds to wait between retries (default: 1)
        exceptions: Tuple of exception types to catch (default: Exception)
    """
    # Your implementation here
    pass


# Test your implementation:
@retry(max_attempts=3, delay=0.1)
def unstable_function():
    import random
    if random.random() < 0.7:
        raise ValueError("Random failure!")
    return "Success!"

# result = unstable_function()
# print(result)''',
            test_cases='''# Test 1: Basic retry works
call_count = 0

@retry(max_attempts=3, delay=0.01)
def fails_twice():
    global call_count
    call_count += 1
    if call_count < 3:
        raise ValueError("Not yet!")
    return "success"

call_count = 0
assert fails_twice() == "success"
assert call_count == 3, f"Expected 3 calls, got {call_count}"

# Test 2: Respects max_attempts
@retry(max_attempts=2, delay=0.01)
def always_fails():
    raise ValueError("Always fails")

try:
    always_fails()
    assert False, "Should have raised ValueError"
except ValueError as e:
    assert str(e) == "Always fails"

# Test 3: Only catches specified exceptions
@retry(max_attempts=3, delay=0.01, exceptions=(KeyError,))
def wrong_exception():
    raise ValueError("Wrong type")

try:
    wrong_exception()
    assert False, "Should have raised ValueError immediately"
except ValueError:
    pass  # Expected

# Test 4: Preserves function metadata
@retry()
def documented_func():
    """This is my docstring"""
    pass

assert documented_func.__name__ == "documented_func"
assert documented_func.__doc__ == "This is my docstring"

print("All tests passed!")''',
            solution='''import time
from functools import wraps

def retry(max_attempts=3, delay=1, exceptions=(Exception,)):
    """
    Decorator that retries a function on failure.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        time.sleep(delay)
            raise last_exception
        return wrapper
    return decorator''',
            explanation="""This problem tests understanding of:
1. **Decorator factories** - Decorators that take arguments require triple nesting
2. **functools.wraps** - Preserving original function metadata
3. **Exception handling** - Catching specific exceptions and re-raising
4. **Closure scope** - How the decorator parameters are captured

Common mistakes:
- Forgetting @wraps, losing function metadata
- Sleeping after the last failed attempt
- Not re-raising the last exception properly
- Using except Exception instead of the configurable tuple""",
            follow_up_questions=json.dumps([
                "How would you add exponential backoff to the delay?",
                "How would you make this decorator work with async functions?",
                "How would you add logging to track each retry attempt?",
                "What if you wanted to retry only on specific exception messages?"
            ])
        ),

        CodingProblem(
            topic="Decorators",
            difficulty=1,
            time_estimate=10,
            title="Timing Decorator",
            description="""Implement a `timing` decorator that measures and prints the execution time of a function.

Requirements:
- Print the function name and execution time in seconds
- Return the original function's return value
- Preserve function metadata
- Handle functions with any arguments""",
            starter_code='''import time
from functools import wraps

def timing(func):
    """
    Decorator that prints the execution time of a function.
    """
    # Your implementation here
    pass


# Test your implementation:
@timing
def slow_function(n):
    """A slow function that sleeps."""
    time.sleep(n)
    return f"Slept for {n} seconds"

# result = slow_function(0.5)
# Should print something like: "slow_function took 0.5012 seconds"
# print(result)  # Should print: "Slept for 0.5 seconds"''',
            test_cases='''import io
import sys

# Capture stdout
old_stdout = sys.stdout
sys.stdout = captured = io.StringIO()

@timing
def add(a, b):
    """Adds two numbers."""
    return a + b

result = add(2, 3)

output = captured.getvalue()
sys.stdout = old_stdout

# Test 1: Returns correct value
assert result == 5, f"Expected 5, got {result}"

# Test 2: Prints timing info
assert "add" in output, "Should print function name"
assert "seconds" in output.lower() or "sec" in output.lower(), "Should mention time"

# Test 3: Preserves metadata
assert add.__name__ == "add"
assert add.__doc__ == "Adds two numbers."

# Test 4: Works with kwargs
@timing
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

sys.stdout = io.StringIO()
result = greet("World", greeting="Hi")
sys.stdout = old_stdout

assert result == "Hi, World!"

print("All tests passed!")''',
            solution='''import time
from functools import wraps

def timing(func):
    """
    Decorator that prints the execution time of a function.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper''',
            explanation="""This is a foundational decorator pattern. Key points:
1. Use `time.perf_counter()` for precise timing (better than `time.time()`)
2. Store the result before calculating time to ensure accurate measurement
3. Always use @wraps to preserve function metadata
4. Use *args and **kwargs to accept any arguments""",
            follow_up_questions=json.dumps([
                "How would you modify this to return the timing as well as the result?",
                "How could you accumulate timing statistics across multiple calls?",
                "How would you handle async functions?"
            ])
        ),

        CodingProblem(
            topic="Decorators",
            difficulty=2,
            time_estimate=15,
            title="Memoization Cache Decorator",
            description="""Implement a `memoize` decorator that caches function results based on arguments.

Requirements:
- Cache results based on function arguments
- Support both positional and keyword arguments
- Add a `cache_clear()` method to clear the cache
- Add a `cache_info()` method that returns hits/misses count
- Preserve function metadata""",
            starter_code='''from functools import wraps

def memoize(func):
    """
    Decorator that caches function results.
    Adds cache_clear() and cache_info() methods.
    """
    # Your implementation here
    pass


# Test your implementation:
@memoize
def fibonacci(n):
    """Calculate fibonacci number recursively."""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(10))  # Should be fast due to caching
# print(fibonacci.cache_info())  # Should show hits and misses
# fibonacci.cache_clear()''',
            test_cases='''# Test 1: Basic caching works
call_count = 0

@memoize
def expensive(x):
    global call_count
    call_count += 1
    return x * 2

call_count = 0
assert expensive(5) == 10
assert expensive(5) == 10  # Should use cache
assert expensive(5) == 10  # Should use cache
assert call_count == 1, f"Expected 1 call, got {call_count}"

# Test 2: Different args are cached separately
call_count = 0
assert expensive(10) == 20
assert call_count == 1

# Test 3: cache_info works
info = expensive.cache_info()
assert "hits" in info or hasattr(info, "hits"), "Should have hits info"
assert "misses" in info or hasattr(info, "misses"), "Should have misses info"

# Test 4: cache_clear works
expensive.cache_clear()
call_count = 0
assert expensive(5) == 10
assert call_count == 1  # Should recompute after clear

# Test 5: Works with kwargs
@memoize
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

assert greet("Alice") == "Hello, Alice"
assert greet("Alice", greeting="Hi") == "Hi, Alice"
assert greet(name="Alice") == "Hello, Alice"  # Should use cache

# Test 6: Preserves metadata
assert expensive.__name__ == "expensive"

print("All tests passed!")''',
            solution='''from functools import wraps

def memoize(func):
    """
    Decorator that caches function results.
    """
    cache = {}
    hits = 0
    misses = 0

    @wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal hits, misses
        # Create a hashable key from args and kwargs
        key = (args, tuple(sorted(kwargs.items())))

        if key in cache:
            hits += 1
            return cache[key]

        misses += 1
        result = func(*args, **kwargs)
        cache[key] = result
        return result

    def cache_clear():
        nonlocal hits, misses
        cache.clear()
        hits = 0
        misses = 0

    def cache_info():
        return {"hits": hits, "misses": misses, "size": len(cache)}

    wrapper.cache_clear = cache_clear
    wrapper.cache_info = cache_info

    return wrapper''',
            explanation="""This implements a simplified version of functools.lru_cache:

1. **Cache key creation**: Convert args and kwargs to a hashable tuple
2. **nonlocal keyword**: Needed to modify closure variables (hits, misses)
3. **Attaching methods**: Functions are objects, so we can add attributes
4. **kwargs handling**: Sort kwargs items for consistent key creation

Limitations of this implementation vs lru_cache:
- No max size limit
- Not thread-safe
- kwargs with unhashable values won't work""",
            follow_up_questions=json.dumps([
                "How would you add a maxsize parameter?",
                "How would you make this thread-safe?",
                "What happens with unhashable arguments like lists?",
                "How does functools.lru_cache handle these issues?"
            ])
        ),

        # ============ CONTEXT MANAGERS ============
        CodingProblem(
            topic="Context Managers",
            difficulty=2,
            time_estimate=15,
            title="Timer Context Manager",
            description="""Implement a `Timer` context manager that measures the time spent in a code block.

Requirements:
- Measure elapsed time in seconds
- Store elapsed time in a `.elapsed` attribute after the block exits
- Optionally print the elapsed time if `verbose=True`
- Support an optional `name` parameter for identification
- Implement using a class with __enter__ and __exit__""",
            starter_code='''import time

class Timer:
    """
    Context manager that measures elapsed time.

    Usage:
        with Timer() as t:
            # do something
        print(f"Took {t.elapsed} seconds")

        with Timer(name="my_operation", verbose=True):
            # do something
        # Prints: "my_operation took X.XX seconds"
    """

    def __init__(self, name=None, verbose=False):
        # Your implementation here
        pass

    def __enter__(self):
        # Your implementation here
        pass

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Your implementation here
        pass


# Test your implementation:
# with Timer(name="test", verbose=True) as t:
#     time.sleep(0.5)
# print(f"Elapsed: {t.elapsed}")''',
            test_cases='''import io
import sys

# Test 1: Basic timing works
with Timer() as t:
    time.sleep(0.1)

assert hasattr(t, 'elapsed'), "Should have elapsed attribute"
assert 0.09 < t.elapsed < 0.2, f"Elapsed should be ~0.1, got {t.elapsed}"

# Test 2: Verbose mode prints
old_stdout = sys.stdout
sys.stdout = captured = io.StringIO()

with Timer(name="test_op", verbose=True) as t:
    time.sleep(0.05)

output = captured.getvalue()
sys.stdout = old_stdout

assert "test_op" in output, "Should print operation name"
assert "sec" in output.lower(), "Should mention seconds"

# Test 3: Non-verbose doesn't print
sys.stdout = captured = io.StringIO()
with Timer(verbose=False) as t:
    pass
output = captured.getvalue()
sys.stdout = old_stdout
assert output == "", "Non-verbose should not print"

# Test 4: Works with exceptions
try:
    with Timer() as t:
        time.sleep(0.05)
        raise ValueError("test error")
except ValueError:
    pass

assert t.elapsed > 0, "Should record time even with exception"

# Test 5: Returns self from __enter__
with Timer() as t:
    assert t is not None, "__enter__ should return self"

print("All tests passed!")''',
            solution='''import time

class Timer:
    """Context manager that measures elapsed time."""

    def __init__(self, name=None, verbose=False):
        self.name = name
        self.verbose = verbose
        self.elapsed = None
        self._start = None

    def __enter__(self):
        self._start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.perf_counter() - self._start
        if self.verbose:
            name = self.name or "Block"
            print(f"{name} took {self.elapsed:.4f} seconds")
        return False  # Don't suppress exceptions''',
            explanation="""Key concepts:
1. **__enter__** returns the object that will be bound to the `as` variable
2. **__exit__** receives exception info (all None if no exception)
3. **Return value of __exit__**: True suppresses the exception, False propagates it
4. Use `time.perf_counter()` for precise timing

The exception parameters in __exit__ allow you to:
- Log errors
- Suppress certain exceptions (return True)
- Perform cleanup regardless of success/failure""",
            follow_up_questions=json.dumps([
                "How would you implement this using @contextmanager decorator?",
                "How could you accumulate timing across multiple uses?",
                "What if you wanted to support nested timing with indentation?"
            ])
        ),

        CodingProblem(
            topic="Context Managers",
            difficulty=2,
            time_estimate=15,
            title="Temporary Directory Context Manager",
            description="""Implement a `TempDirectory` context manager that creates a temporary directory and cleans it up on exit.

Requirements:
- Create a unique temporary directory on enter
- Return the directory path from __enter__
- Delete the directory and all contents on exit (even if exception occurs)
- Allow optional prefix for the directory name
- Use the tempfile and shutil modules""",
            starter_code='''import os
import tempfile
import shutil

class TempDirectory:
    """
    Context manager that creates and cleans up a temporary directory.

    Usage:
        with TempDirectory(prefix="myapp_") as tmpdir:
            # tmpdir is a path string to the temp directory
            filepath = os.path.join(tmpdir, "test.txt")
            with open(filepath, "w") as f:
                f.write("hello")
        # Directory is automatically deleted here
    """

    def __init__(self, prefix=None):
        # Your implementation here
        pass

    def __enter__(self):
        # Your implementation here
        pass

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Your implementation here
        pass


# Test your implementation:
# with TempDirectory(prefix="test_") as tmpdir:
#     print(f"Working in: {tmpdir}")
#     # Create some files...
# print("Directory cleaned up!")''',
            test_cases='''# Test 1: Creates directory
with TempDirectory() as tmpdir:
    assert os.path.exists(tmpdir), "Directory should exist"
    assert os.path.isdir(tmpdir), "Should be a directory"
    saved_path = tmpdir

# Test 2: Cleans up after exit
assert not os.path.exists(saved_path), "Directory should be deleted after exit"

# Test 3: Prefix works
with TempDirectory(prefix="myprefix_") as tmpdir:
    dirname = os.path.basename(tmpdir)
    assert dirname.startswith("myprefix_"), f"Should start with prefix, got {dirname}"

# Test 4: Can create files inside
with TempDirectory() as tmpdir:
    filepath = os.path.join(tmpdir, "test.txt")
    with open(filepath, "w") as f:
        f.write("hello")
    assert os.path.exists(filepath)

    # Create subdirectory with files
    subdir = os.path.join(tmpdir, "subdir")
    os.makedirs(subdir)
    with open(os.path.join(subdir, "nested.txt"), "w") as f:
        f.write("nested")
    saved_path = tmpdir

# Test 5: Cleans up nested files/dirs
assert not os.path.exists(saved_path), "Should clean up nested contents too"

# Test 6: Cleans up even on exception
try:
    with TempDirectory() as tmpdir:
        saved_path = tmpdir
        raise ValueError("test error")
except ValueError:
    pass

assert not os.path.exists(saved_path), "Should clean up even after exception"

print("All tests passed!")''',
            solution='''import os
import tempfile
import shutil

class TempDirectory:
    """Context manager that creates and cleans up a temporary directory."""

    def __init__(self, prefix=None):
        self.prefix = prefix
        self._path = None

    def __enter__(self):
        self._path = tempfile.mkdtemp(prefix=self.prefix)
        return self._path

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._path and os.path.exists(self._path):
            shutil.rmtree(self._path)
        return False  # Don't suppress exceptions''',
            explanation="""This demonstrates:
1. **Resource management**: Acquire resource in __enter__, release in __exit__
2. **tempfile.mkdtemp()**: Creates a unique temporary directory
3. **shutil.rmtree()**: Recursively deletes directory and contents
4. **Exception safety**: Cleanup happens even if an exception occurs

Important: Always check if the path exists before deletion, as the directory might have been deleted manually inside the context.""",
            follow_up_questions=json.dumps([
                "How would you implement this with @contextmanager?",
                "What if you wanted to keep the directory on failure for debugging?",
                "How could you make it optionally not clean up (for debugging)?",
                "How does Python's tempfile.TemporaryDirectory compare?"
            ])
        ),

        CodingProblem(
            topic="Context Managers",
            difficulty=3,
            time_estimate=20,
            title="Database Transaction Context Manager",
            description="""Implement a `Transaction` context manager for database-like operations.

Requirements:
- Accept a 'connection' object with commit() and rollback() methods
- Automatically commit on successful exit
- Automatically rollback on exception
- Support nested transactions (savepoints) - optional
- Allow manual commit/rollback within the context""",
            starter_code='''class MockConnection:
    """Simulates a database connection for testing."""
    def __init__(self):
        self.committed = False
        self.rolled_back = False
        self.operations = []

    def execute(self, query):
        self.operations.append(query)

    def commit(self):
        self.committed = True
        self.rolled_back = False

    def rollback(self):
        self.rolled_back = True
        self.committed = False


class Transaction:
    """
    Context manager for database transactions.

    Usage:
        conn = get_connection()
        with Transaction(conn):
            conn.execute("INSERT INTO users VALUES (1, 'Alice')")
            conn.execute("UPDATE accounts SET balance = 100")
        # Automatically commits if no exception

        with Transaction(conn):
            conn.execute("DELETE FROM users")
            raise ValueError("Oops!")
        # Automatically rolls back on exception
    """

    def __init__(self, connection):
        # Your implementation here
        pass

    def __enter__(self):
        # Your implementation here
        pass

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Your implementation here
        pass


# Test your implementation:
# conn = MockConnection()
# with Transaction(conn):
#     conn.execute("INSERT ...")
# print(conn.committed)  # True''',
            test_cases='''# Test 1: Commits on success
conn = MockConnection()
with Transaction(conn):
    conn.execute("INSERT INTO users VALUES (1)")
    conn.execute("UPDATE accounts SET x = 1")

assert conn.committed, "Should commit on success"
assert not conn.rolled_back, "Should not rollback on success"
assert len(conn.operations) == 2

# Test 2: Rollback on exception
conn = MockConnection()
try:
    with Transaction(conn):
        conn.execute("DELETE FROM users")
        raise ValueError("Database error!")
except ValueError:
    pass

assert conn.rolled_back, "Should rollback on exception"
assert not conn.committed, "Should not commit on exception"

# Test 3: Exception propagates
conn = MockConnection()
exception_caught = False
try:
    with Transaction(conn):
        raise RuntimeError("Test error")
except RuntimeError:
    exception_caught = True

assert exception_caught, "Exception should propagate"
assert conn.rolled_back, "Should still rollback"

# Test 4: Returns connection from enter
conn = MockConnection()
with Transaction(conn) as tx_conn:
    assert tx_conn is conn or tx_conn is not None, "Should return something useful"

# Test 5: Empty transaction commits
conn = MockConnection()
with Transaction(conn):
    pass

assert conn.committed, "Empty transaction should commit"

print("All tests passed!")''',
            solution='''class Transaction:
    """Context manager for database transactions."""

    def __init__(self, connection):
        self.connection = connection

    def __enter__(self):
        return self.connection

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            # An exception occurred - rollback
            self.connection.rollback()
        else:
            # No exception - commit
            self.connection.commit()
        return False  # Don't suppress exceptions''',
            explanation="""This is the classic database transaction pattern:
1. **Start transaction** implicitly when entering the context
2. **Commit on success**: If no exception, changes are permanent
3. **Rollback on failure**: Any exception triggers rollback
4. **Exception propagation**: Return False to let exceptions bubble up

Real-world considerations:
- Connection pooling and thread safety
- Nested transactions (savepoints)
- Connection state management
- Deadlock handling""",
            follow_up_questions=json.dumps([
                "How would you implement savepoints for nested transactions?",
                "What if the commit itself raises an exception?",
                "How would you handle connection timeouts?",
                "How does SQLAlchemy's session context manager compare?"
            ])
        ),

        # ============ GENERATORS ============
        CodingProblem(
            topic="Generators",
            difficulty=2,
            time_estimate=15,
            title="Chunked Iterator",
            description="""Implement a `chunked` generator that yields items from an iterable in chunks of a specified size.

Requirements:
- Accept any iterable (list, generator, file, etc.)
- Yield lists of at most `chunk_size` items
- The last chunk may be smaller than `chunk_size`
- Should work lazily (don't load entire iterable into memory)""",
            starter_code='''def chunked(iterable, chunk_size):
    """
    Yield successive chunks from iterable.

    Args:
        iterable: Any iterable to chunk
        chunk_size: Maximum size of each chunk

    Yields:
        Lists of at most chunk_size items

    Example:
        list(chunked([1, 2, 3, 4, 5], 2))
        # Returns: [[1, 2], [3, 4], [5]]
    """
    # Your implementation here
    pass


# Test your implementation:
# for chunk in chunked(range(10), 3):
#     print(chunk)
# Output: [0, 1, 2], [3, 4, 5], [6, 7, 8], [9]''',
            test_cases='''# Test 1: Basic chunking
result = list(chunked([1, 2, 3, 4, 5], 2))
assert result == [[1, 2], [3, 4], [5]], f"Got {result}"

# Test 2: Exact division
result = list(chunked([1, 2, 3, 4], 2))
assert result == [[1, 2], [3, 4]]

# Test 3: Chunk size larger than iterable
result = list(chunked([1, 2], 5))
assert result == [[1, 2]]

# Test 4: Single item chunks
result = list(chunked([1, 2, 3], 1))
assert result == [[1], [2], [3]]

# Test 5: Empty iterable
result = list(chunked([], 3))
assert result == []

# Test 6: Works with generators (lazy)
def gen():
    for i in range(5):
        yield i

result = list(chunked(gen(), 2))
assert result == [[0, 1], [2, 3], [4]]

# Test 7: Works with strings
result = list(chunked("abcde", 2))
assert result == [['a', 'b'], ['c', 'd'], ['e']]

# Test 8: Is actually lazy
call_count = 0
def counting_gen():
    global call_count
    for i in range(100):
        call_count += 1
        yield i

call_count = 0
gen = chunked(counting_gen(), 10)
first_chunk = next(gen)
assert call_count == 10, f"Should only process 10 items, processed {call_count}"

print("All tests passed!")''',
            solution='''def chunked(iterable, chunk_size):
    """Yield successive chunks from iterable."""
    iterator = iter(iterable)
    while True:
        chunk = []
        try:
            for _ in range(chunk_size):
                chunk.append(next(iterator))
        except StopIteration:
            if chunk:
                yield chunk
            return
        yield chunk''',
            explanation="""Key concepts:
1. **iter()**: Convert any iterable to an iterator for manual iteration
2. **next()**: Get the next item, raises StopIteration when exhausted
3. **Lazy evaluation**: Only process items as needed
4. **Generator function**: Using yield makes this a generator

Alternative using itertools:
```python
from itertools import islice
def chunked(iterable, size):
    it = iter(iterable)
    while chunk := list(islice(it, size)):
        yield chunk
```""",
            follow_up_questions=json.dumps([
                "How would you implement this to yield tuples instead of lists?",
                "What if you wanted overlapping chunks (sliding window)?",
                "How does more_itertools.chunked handle this?",
                "How would you parallelize processing of chunks?"
            ])
        ),

        CodingProblem(
            topic="Generators",
            difficulty=2,
            time_estimate=15,
            title="Flatten Nested Structure",
            description="""Implement a `flatten` generator that recursively flattens nested iterables.

Requirements:
- Flatten arbitrarily nested lists/tuples
- Treat strings as atomic (don't iterate into characters)
- Should be lazy (yield items one at a time)
- Handle mixed nesting depths""",
            starter_code='''def flatten(iterable):
    """
    Recursively flatten nested iterables.

    Strings are treated as atomic (not flattened into characters).

    Args:
        iterable: A potentially nested iterable

    Yields:
        Individual non-iterable items

    Example:
        list(flatten([1, [2, 3], [[4, 5], 6]]))
        # Returns: [1, 2, 3, 4, 5, 6]

        list(flatten([1, "hello", [2, ["world"]]]))
        # Returns: [1, "hello", 2, "world"]
    """
    # Your implementation here
    pass


# Test your implementation:
# for item in flatten([1, [2, [3, [4]]]]):
#     print(item)''',
            test_cases='''# Test 1: Basic flattening
result = list(flatten([1, [2, 3], [4, [5, 6]]]))
assert result == [1, 2, 3, 4, 5, 6], f"Got {result}"

# Test 2: Deep nesting
result = list(flatten([[[1]], [[2]], [[[3]]]]))
assert result == [1, 2, 3]

# Test 3: Already flat
result = list(flatten([1, 2, 3]))
assert result == [1, 2, 3]

# Test 4: Empty lists
result = list(flatten([1, [], 2, [[]], 3]))
assert result == [1, 2, 3]

# Test 5: Strings are atomic
result = list(flatten(["hello", ["world", ["!"]]]))
assert result == ["hello", "world", "!"]

# Test 6: Mixed types
result = list(flatten([1, (2, 3), [4, (5, 6)]]))
assert result == [1, 2, 3, 4, 5, 6]

# Test 7: Single non-iterable
result = list(flatten([42]))
assert result == [42]

# Test 8: Empty input
result = list(flatten([]))
assert result == []

# Test 9: Is lazy
def gen_with_error():
    yield 1
    yield [2, 3]
    raise ValueError("Should not reach here")

gen = flatten(gen_with_error())
assert next(gen) == 1
assert next(gen) == 2

print("All tests passed!")''',
            solution='''def flatten(iterable):
    """Recursively flatten nested iterables."""
    for item in iterable:
        # Check if item is iterable but not a string
        if hasattr(item, '__iter__') and not isinstance(item, (str, bytes)):
            yield from flatten(item)
        else:
            yield item''',
            explanation="""Key concepts:
1. **yield from**: Delegates to a sub-generator, yielding all its values
2. **hasattr(item, '__iter__')**: Check if item is iterable
3. **String handling**: Strings are iterable but we treat them as atomic
4. **Recursion with generators**: Natural fit for tree-like structures

Alternative check for iterability:
```python
from collections.abc import Iterable
if isinstance(item, Iterable) and not isinstance(item, (str, bytes)):
```""",
            follow_up_questions=json.dumps([
                "How would you add a depth limit to stop flattening at a certain level?",
                "What about flattening dictionaries?",
                "How would you handle circular references?",
                "What's the space complexity of this recursive approach?"
            ])
        ),

        CodingProblem(
            topic="Generators",
            difficulty=3,
            time_estimate=20,
            title="Sliding Window Generator",
            description="""Implement a `sliding_window` generator that yields overlapping windows from an iterable.

Requirements:
- Yield tuples of exactly `window_size` consecutive elements
- Windows overlap by `window_size - 1` elements
- Should work with any iterable (including generators)
- Must be memory-efficient (don't store entire iterable)""",
            starter_code='''from collections import deque

def sliding_window(iterable, window_size):
    """
    Generate overlapping windows from iterable.

    Args:
        iterable: Source iterable
        window_size: Size of each window (must be > 0)

    Yields:
        Tuples of window_size consecutive elements

    Example:
        list(sliding_window([1, 2, 3, 4, 5], 3))
        # Returns: [(1, 2, 3), (2, 3, 4), (3, 4, 5)]
    """
    # Your implementation here
    pass


# Test your implementation:
# for window in sliding_window(range(5), 3):
#     print(window)''',
            test_cases='''# Test 1: Basic sliding window
result = list(sliding_window([1, 2, 3, 4, 5], 3))
assert result == [(1, 2, 3), (2, 3, 4), (3, 4, 5)], f"Got {result}"

# Test 2: Window size of 2
result = list(sliding_window([1, 2, 3, 4], 2))
assert result == [(1, 2), (2, 3), (3, 4)]

# Test 3: Window size equals length
result = list(sliding_window([1, 2, 3], 3))
assert result == [(1, 2, 3)]

# Test 4: Window size larger than iterable
result = list(sliding_window([1, 2], 5))
assert result == []

# Test 5: Window size of 1
result = list(sliding_window([1, 2, 3], 1))
assert result == [(1,), (2,), (3,)]

# Test 6: Works with strings
result = list(sliding_window("abcd", 2))
assert result == [('a', 'b'), ('b', 'c'), ('c', 'd')]

# Test 7: Works with generators
def gen():
    yield from range(5)

result = list(sliding_window(gen(), 3))
assert result == [(0, 1, 2), (1, 2, 3), (2, 3, 4)]

# Test 8: Memory efficient (uses deque, not list)
# This test just ensures it works with large inputs
large_result = list(sliding_window(range(1000), 3))
assert len(large_result) == 998
assert large_result[0] == (0, 1, 2)
assert large_result[-1] == (997, 998, 999)

print("All tests passed!")''',
            solution='''from collections import deque

def sliding_window(iterable, window_size):
    """Generate overlapping windows from iterable."""
    iterator = iter(iterable)
    window = deque(maxlen=window_size)

    # Fill the initial window
    for _ in range(window_size):
        try:
            window.append(next(iterator))
        except StopIteration:
            return  # Not enough elements

    yield tuple(window)

    # Slide the window
    for item in iterator:
        window.append(item)  # deque automatically removes oldest
        yield tuple(window)''',
            explanation="""Key concepts:
1. **deque with maxlen**: Automatically discards oldest elements when full
2. **Two-phase approach**: Fill window first, then slide
3. **Memory efficiency**: Only stores `window_size` elements at a time
4. **tuple conversion**: Return immutable windows

Python 3.10+ has `itertools.pairwise()` for window_size=2:
```python
from itertools import pairwise
list(pairwise([1, 2, 3, 4]))  # [(1, 2), (2, 3), (3, 4)]
```""",
            follow_up_questions=json.dumps([
                "How would you implement a step parameter (non-overlapping windows)?",
                "What if you wanted to yield partial windows at the end?",
                "How does this compare to itertools.pairwise()?",
                "How would you implement this for 2D arrays?"
            ])
        ),

        # ============ OOP DESIGN ============
        CodingProblem(
            topic="OOP Design",
            difficulty=2,
            time_estimate=20,
            title="Implement a LRU Cache",
            description="""Implement an LRU (Least Recently Used) Cache class from scratch.

Requirements:
- Fixed capacity set at initialization
- O(1) average time for get() and put() operations
- When capacity is exceeded, evict the least recently used item
- Both get() and put() should update the item's "recency"
- Implement using OrderedDict for simplicity (or dict + doubly linked list for advanced)""",
            starter_code='''from collections import OrderedDict

class LRUCache:
    """
    Least Recently Used (LRU) Cache implementation.

    Usage:
        cache = LRUCache(capacity=2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.get("a")      # Returns 1, marks "a" as recently used
        cache.put("c", 3)   # Evicts "b" (least recently used)
        cache.get("b")      # Returns None (was evicted)
    """

    def __init__(self, capacity: int):
        """Initialize cache with given capacity."""
        # Your implementation here
        pass

    def get(self, key):
        """
        Get value by key. Returns None if not found.
        Marks the item as recently used.
        """
        # Your implementation here
        pass

    def put(self, key, value):
        """
        Insert or update a key-value pair.
        Evicts least recently used item if at capacity.
        """
        # Your implementation here
        pass


# Test your implementation:
# cache = LRUCache(2)
# cache.put("a", 1)
# cache.put("b", 2)
# print(cache.get("a"))  # 1
# cache.put("c", 3)      # Evicts "b"
# print(cache.get("b"))  # None''',
            test_cases='''# Test 1: Basic get and put
cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
assert cache.get("a") == 1
assert cache.get("b") == 2

# Test 2: Get returns None for missing keys
cache = LRUCache(2)
assert cache.get("missing") is None

# Test 3: Eviction when over capacity
cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.put("c", 3)  # Should evict "a"
assert cache.get("a") is None
assert cache.get("b") == 2
assert cache.get("c") == 3

# Test 4: Get updates recency
cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.get("a")      # Access "a", making it recently used
cache.put("c", 3)   # Should evict "b" (not "a")
assert cache.get("a") == 1
assert cache.get("b") is None
assert cache.get("c") == 3

# Test 5: Put updates recency
cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.put("a", 10)  # Update "a", making it recently used
cache.put("c", 3)   # Should evict "b" (not "a")
assert cache.get("a") == 10
assert cache.get("b") is None

# Test 6: Capacity of 1
cache = LRUCache(1)
cache.put("a", 1)
cache.put("b", 2)
assert cache.get("a") is None
assert cache.get("b") == 2

print("All tests passed!")''',
            solution='''from collections import OrderedDict

class LRUCache:
    """LRU Cache using OrderedDict."""

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return None
        # Move to end (most recently used)
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            # Update existing and move to end
            self.cache.move_to_end(key)
        self.cache[key] = value

        if len(self.cache) > self.capacity:
            # Remove oldest (first item)
            self.cache.popitem(last=False)''',
            explanation="""OrderedDict maintains insertion order and provides O(1) operations:
- **move_to_end(key)**: O(1) to mark as recently used
- **popitem(last=False)**: O(1) to remove oldest item

The classic interview approach uses a dict + doubly linked list:
- Dict maps key -> node
- Linked list maintains order (head = oldest, tail = newest)
- Both operations are O(1)

functools.lru_cache uses a similar approach internally.""",
            follow_up_questions=json.dumps([
                "How would you implement this with a doubly linked list?",
                "How would you add TTL (time-to-live) for entries?",
                "How would you make this thread-safe?",
                "What about an LFU (Least Frequently Used) cache?"
            ])
        ),

        CodingProblem(
            topic="OOP Design",
            difficulty=2,
            time_estimate=15,
            title="Implement a Singleton Pattern",
            description="""Implement a Singleton metaclass that ensures only one instance of a class exists.

Requirements:
- Any class using this metaclass should only have one instance
- Subsequent instantiation attempts return the same instance
- Should work with classes that have __init__ arguments
- Thread-safety is a bonus (not required for basic implementation)""",
            starter_code='''class Singleton(type):
    """
    Metaclass that creates Singleton classes.

    Usage:
        class Database(metaclass=Singleton):
            def __init__(self, url):
                self.url = url

        db1 = Database("localhost")
        db2 = Database("other")  # Returns same instance as db1
        assert db1 is db2
    """

    # Your implementation here
    pass


# Test your implementation:
# class Config(metaclass=Singleton):
#     def __init__(self, env="dev"):
#         self.env = env
#
# c1 = Config("production")
# c2 = Config("development")
# print(c1 is c2)  # True
# print(c1.env)    # "production" (first call's value)''',
            test_cases='''# Test 1: Same instance returned
class Database(metaclass=Singleton):
    def __init__(self, url):
        self.url = url

db1 = Database("localhost:5432")
db2 = Database("other:1234")
assert db1 is db2, "Should return same instance"

# Test 2: First init values are kept
assert db1.url == "localhost:5432", "Should keep first init values"

# Test 3: Works with multiple singleton classes
class Config(metaclass=Singleton):
    def __init__(self, env):
        self.env = env

class Logger(metaclass=Singleton):
    def __init__(self, level):
        self.level = level

config1 = Config("prod")
config2 = Config("dev")
logger1 = Logger("DEBUG")
logger2 = Logger("INFO")

assert config1 is config2
assert logger1 is logger2
assert config1 is not logger1  # Different classes

# Test 4: Each class has its own singleton
assert config1.env == "prod"
assert logger1.level == "DEBUG"

# Test 5: Works with no-arg init
class Simple(metaclass=Singleton):
    def __init__(self):
        self.value = 42

s1 = Simple()
s2 = Simple()
assert s1 is s2
assert s1.value == 42

print("All tests passed!")''',
            solution='''class Singleton(type):
    """Metaclass that creates Singleton classes."""

    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            # Create the instance using type's __call__
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]''',
            explanation="""How metaclasses work:
1. When you define `class Foo(metaclass=Singleton)`, Singleton is used to create Foo
2. When you call `Foo()`, Singleton.__call__ is invoked (not Foo.__call__)
3. We intercept instantiation and return cached instance if it exists

Key insight: `type.__call__` is what creates instances. By overriding it in our metaclass, we control instance creation.

Thread-safe version would use:
```python
import threading
_lock = threading.Lock()
with _lock:
    if cls not in cls._instances:
        ...
```""",
            follow_up_questions=json.dumps([
                "How would you make this thread-safe?",
                "What are the downsides of the Singleton pattern?",
                "How would you implement Singleton using __new__ instead?",
                "How would you reset a Singleton for testing?"
            ])
        ),

        CodingProblem(
            topic="OOP Design",
            difficulty=3,
            time_estimate=25,
            title="Implement a Plugin System",
            description="""Design a plugin system where plugins register themselves automatically when their class is defined.

Requirements:
- Base Plugin class with a metaclass that auto-registers subclasses
- Each plugin must have a `name` class attribute
- PluginRegistry class to discover and instantiate plugins by name
- Plugins should be able to define a `process(data)` method""",
            starter_code='''class PluginRegistry:
    """Registry that stores and retrieves plugin classes."""
    _plugins = {}

    @classmethod
    def register(cls, plugin_class):
        """Register a plugin class by its name."""
        # Your implementation here
        pass

    @classmethod
    def get(cls, name):
        """Get a plugin class by name."""
        # Your implementation here
        pass

    @classmethod
    def list_plugins(cls):
        """List all registered plugin names."""
        # Your implementation here
        pass


class PluginMeta(type):
    """Metaclass that auto-registers plugin subclasses."""

    def __new__(mcs, name, bases, namespace):
        # Your implementation here
        pass


class Plugin(metaclass=PluginMeta):
    """Base class for all plugins."""
    name = None  # Subclasses should override

    def process(self, data):
        raise NotImplementedError


# Example usage (for testing):
# class UppercasePlugin(Plugin):
#     name = "uppercase"
#     def process(self, data):
#         return data.upper()
#
# plugin = PluginRegistry.get("uppercase")()
# print(plugin.process("hello"))  # "HELLO"''',
            test_cases='''# Define some test plugins
class UppercasePlugin(Plugin):
    name = "uppercase"
    def process(self, data):
        return data.upper()

class ReversePlugin(Plugin):
    name = "reverse"
    def process(self, data):
        return data[::-1]

class DoublePlugin(Plugin):
    name = "double"
    def process(self, data):
        return data * 2

# Test 1: Plugins are auto-registered
plugins = PluginRegistry.list_plugins()
assert "uppercase" in plugins, f"uppercase not in {plugins}"
assert "reverse" in plugins
assert "double" in plugins

# Test 2: Can retrieve plugins by name
uppercase_cls = PluginRegistry.get("uppercase")
assert uppercase_cls is UppercasePlugin

# Test 3: Retrieved plugins work
plugin = PluginRegistry.get("uppercase")()
assert plugin.process("hello") == "HELLO"

plugin = PluginRegistry.get("reverse")()
assert plugin.process("hello") == "olleh"

# Test 4: Unknown plugin returns None
assert PluginRegistry.get("unknown") is None

# Test 5: Base Plugin class is not registered
assert "None" not in plugins
assert Plugin not in PluginRegistry._plugins.values()

# Test 6: Plugins can be instantiated and used
for name in PluginRegistry.list_plugins():
    plugin = PluginRegistry.get(name)()
    result = plugin.process("test")
    assert result is not None

print("All tests passed!")''',
            solution='''class PluginRegistry:
    """Registry that stores and retrieves plugin classes."""
    _plugins = {}

    @classmethod
    def register(cls, plugin_class):
        if plugin_class.name:
            cls._plugins[plugin_class.name] = plugin_class

    @classmethod
    def get(cls, name):
        return cls._plugins.get(name)

    @classmethod
    def list_plugins(cls):
        return list(cls._plugins.keys())


class PluginMeta(type):
    """Metaclass that auto-registers plugin subclasses."""

    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        # Don't register the base Plugin class itself
        if bases:  # Has parent classes (is a subclass)
            PluginRegistry.register(cls)
        return cls


class Plugin(metaclass=PluginMeta):
    """Base class for all plugins."""
    name = None

    def process(self, data):
        raise NotImplementedError''',
            explanation="""This demonstrates several advanced OOP concepts:

1. **Metaclass for auto-registration**: When a class is defined, __new__ is called
2. **Class-level registry**: Plugins stored at class definition time
3. **Base class filtering**: Don't register the base Plugin class
4. **Lazy instantiation**: Registry stores classes, not instances

Real-world uses:
- Django's model registration
- pytest's plugin system
- Flask's extension pattern
- Serializer registries""",
            follow_up_questions=json.dumps([
                "How would you add plugin priority/ordering?",
                "How would you handle plugin dependencies?",
                "How could you load plugins from external packages?",
                "What about plugin configuration/initialization?"
            ])
        ),

        # ============ ERROR HANDLING ============
        CodingProblem(
            topic="Error Handling",
            difficulty=2,
            time_estimate=15,
            title="Custom Exception Hierarchy",
            description="""Design a custom exception hierarchy for a web API client library.

Requirements:
- Base APIError exception with message and optional response data
- Specific exceptions for different HTTP error categories:
  - AuthenticationError (401)
  - AuthorizationError (403)
  - NotFoundError (404)
  - RateLimitError (429)
  - ServerError (500+)
- Each exception should store the HTTP status code and response body
- Implement a factory function that creates the appropriate exception from a status code""",
            starter_code='''class APIError(Exception):
    """Base exception for API errors."""

    def __init__(self, message, status_code=None, response_body=None):
        # Your implementation here
        pass


class AuthenticationError(APIError):
    """Raised when authentication fails (401)."""
    pass


class AuthorizationError(APIError):
    """Raised when authorization fails (403)."""
    pass


class NotFoundError(APIError):
    """Raised when resource is not found (404)."""
    pass


class RateLimitError(APIError):
    """Raised when rate limit is exceeded (429)."""
    pass


class ServerError(APIError):
    """Raised for server errors (500+)."""
    pass


def create_api_error(status_code, message, response_body=None):
    """
    Factory function that creates the appropriate exception type.

    Args:
        status_code: HTTP status code
        message: Error message
        response_body: Optional response body dict

    Returns:
        Appropriate APIError subclass instance
    """
    # Your implementation here
    pass


# Test your implementation:
# error = create_api_error(404, "User not found", {"detail": "No user with ID 123"})
# print(type(error).__name__)  # NotFoundError
# print(error.status_code)     # 404''',
            test_cases='''# Test 1: Base APIError works
error = APIError("Something went wrong", 500, {"error": "details"})
assert str(error) == "Something went wrong" or "Something went wrong" in str(error)
assert error.status_code == 500
assert error.response_body == {"error": "details"}

# Test 2: Subclasses inherit properly
auth_error = AuthenticationError("Invalid token", 401)
assert isinstance(auth_error, APIError)
assert auth_error.status_code == 401

# Test 3: Factory creates correct types
assert isinstance(create_api_error(401, "Unauthorized"), AuthenticationError)
assert isinstance(create_api_error(403, "Forbidden"), AuthorizationError)
assert isinstance(create_api_error(404, "Not found"), NotFoundError)
assert isinstance(create_api_error(429, "Rate limited"), RateLimitError)
assert isinstance(create_api_error(500, "Server error"), ServerError)
assert isinstance(create_api_error(503, "Service unavailable"), ServerError)

# Test 4: Factory passes all arguments
error = create_api_error(404, "User not found", {"user_id": 123})
assert error.message == "User not found" or str(error) == "User not found"
assert error.status_code == 404
assert error.response_body == {"user_id": 123}

# Test 5: Unknown status codes return base APIError
error = create_api_error(418, "I'm a teapot")
assert type(error) == APIError or isinstance(error, APIError)

# Test 6: Exceptions can be caught by base class
try:
    raise create_api_error(401, "Login required")
except APIError as e:
    assert e.status_code == 401

# Test 7: Exceptions can be caught by specific class
try:
    raise create_api_error(404, "Not found")
except NotFoundError:
    pass  # Expected
except APIError:
    assert False, "Should be caught by NotFoundError first"

print("All tests passed!")''',
            solution='''class APIError(Exception):
    """Base exception for API errors."""

    def __init__(self, message, status_code=None, response_body=None):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.response_body = response_body


class AuthenticationError(APIError):
    """Raised when authentication fails (401)."""
    pass


class AuthorizationError(APIError):
    """Raised when authorization fails (403)."""
    pass


class NotFoundError(APIError):
    """Raised when resource is not found (404)."""
    pass


class RateLimitError(APIError):
    """Raised when rate limit is exceeded (429)."""
    pass


class ServerError(APIError):
    """Raised for server errors (500+)."""
    pass


def create_api_error(status_code, message, response_body=None):
    """Factory function that creates the appropriate exception type."""
    error_map = {
        401: AuthenticationError,
        403: AuthorizationError,
        404: NotFoundError,
        429: RateLimitError,
    }

    if status_code >= 500:
        error_class = ServerError
    else:
        error_class = error_map.get(status_code, APIError)

    return error_class(message, status_code, response_body)''',
            explanation="""Exception design best practices:

1. **Hierarchy**: Specific exceptions inherit from general ones
2. **Rich context**: Store relevant data (status_code, response_body)
3. **Factory pattern**: Centralize exception creation logic
4. **Catch ordering**: Specific exceptions before general ones

This pattern is used by:
- requests library (HTTPError hierarchy)
- boto3 (ClientError with error codes)
- Django REST Framework (APIException subclasses)""",
            follow_up_questions=json.dumps([
                "How would you add retry suggestions for certain errors?",
                "How would you integrate with logging?",
                "What about serializing exceptions for API responses?",
                "How does requests library structure its exceptions?"
            ])
        ),

        # ============ DATA PROCESSING ============
        CodingProblem(
            topic="Data Processing",
            difficulty=2,
            time_estimate=15,
            title="CSV Parser with Type Inference",
            description="""Implement a simple CSV parser that automatically infers column types.

Requirements:
- Parse CSV string or file-like object
- Infer types: int, float, bool, str
- Return list of dictionaries with appropriate types
- Handle empty values (convert to None)
- First row is assumed to be headers""",
            starter_code='''def infer_type(value):
    """
    Infer the Python type of a string value.
    Returns the converted value.

    Type priority: int > float > bool > str
    Empty string returns None
    """
    # Your implementation here
    pass


def parse_csv(csv_data):
    """
    Parse CSV data with automatic type inference.

    Args:
        csv_data: CSV string with header row

    Returns:
        List of dictionaries with inferred types

    Example:
        data = "name,age,active\\nAlice,30,true\\nBob,25,false"
        result = parse_csv(data)
        # [{"name": "Alice", "age": 30, "active": True},
        #  {"name": "Bob", "age": 25, "active": False}]
    """
    # Your implementation here
    pass


# Test your implementation:
# csv = "name,age,score\\nAlice,30,95.5\\nBob,25,88.0"
# print(parse_csv(csv))''',
            test_cases='''# Test 1: Basic parsing with type inference
csv_data = """name,age,score
Alice,30,95.5
Bob,25,88.0"""

result = parse_csv(csv_data)
assert len(result) == 2
assert result[0]["name"] == "Alice"
assert result[0]["age"] == 30  # int
assert result[0]["score"] == 95.5  # float
assert result[1]["age"] == 25

# Test 2: Boolean inference
csv_data = """item,active,enabled
Widget,true,True
Gadget,false,False"""

result = parse_csv(csv_data)
assert result[0]["active"] is True
assert result[0]["enabled"] is True
assert result[1]["active"] is False

# Test 3: Empty values become None
csv_data = """name,value
Item1,100
Item2,"""

result = parse_csv(csv_data)
assert result[0]["value"] == 100
assert result[1]["value"] is None

# Test 4: Integer vs float detection
csv_data = """a,b,c
1,1.0,1.5"""

result = parse_csv(csv_data)
assert result[0]["a"] == 1 and isinstance(result[0]["a"], int)
assert result[0]["b"] == 1.0 and isinstance(result[0]["b"], float)
assert result[0]["c"] == 1.5

# Test 5: Strings that look like numbers stay strings
csv_data = """id,phone
001,555-1234"""

result = parse_csv(csv_data)
assert result[0]["id"] == "001" or result[0]["id"] == 1  # Accept either
assert result[0]["phone"] == "555-1234"

# Test 6: Single row
csv_data = """x,y
1,2"""
result = parse_csv(csv_data)
assert len(result) == 1

print("All tests passed!")''',
            solution='''def infer_type(value):
    """Infer the Python type of a string value."""
    value = value.strip()

    if not value:
        return None

    # Try int
    try:
        if value.isdigit() or (value[0] == '-' and value[1:].isdigit()):
            return int(value)
    except (ValueError, IndexError):
        pass

    # Try float
    try:
        float_val = float(value)
        if '.' in value or 'e' in value.lower():
            return float_val
    except ValueError:
        pass

    # Try bool
    if value.lower() in ('true', 'yes', '1'):
        return True
    if value.lower() in ('false', 'no', '0'):
        return False

    return value


def parse_csv(csv_data):
    """Parse CSV data with automatic type inference."""
    lines = csv_data.strip().split('\\n')
    if not lines:
        return []

    headers = [h.strip() for h in lines[0].split(',')]
    result = []

    for line in lines[1:]:
        if not line.strip():
            continue
        values = line.split(',')
        row = {}
        for i, header in enumerate(headers):
            value = values[i] if i < len(values) else ''
            row[header] = infer_type(value)
        result.append(row)

    return result''',
            explanation="""Type inference strategy:
1. **Empty first**: Empty strings become None
2. **Integer check**: Pure digits (with optional negative sign)
3. **Float check**: Contains decimal point or scientific notation
4. **Boolean check**: Common boolean string representations
5. **String fallback**: Everything else stays as string

Real-world considerations:
- Handle quoted fields with commas inside
- Support different delimiters
- Handle different date formats
- Consider pandas for production use""",
            follow_up_questions=json.dumps([
                "How would you handle quoted fields with commas?",
                "How would you add date/datetime inference?",
                "What about handling different encodings?",
                "How does pandas handle type inference?"
            ])
        ),

        # ============ TESTING ============
        CodingProblem(
            topic="Testing",
            difficulty=2,
            time_estimate=15,
            title="Write Tests with Mocking",
            description="""Given a UserService class that depends on an external API, write tests using mocking.

The UserService has methods:
- `get_user(user_id)`: Fetches user from API
- `create_user(name, email)`: Creates user via API
- `is_premium(user_id)`: Checks if user has premium status

Write tests that mock the API client to test the UserService in isolation.""",
            starter_code='''from unittest.mock import Mock, patch

class APIClient:
    """External API client (to be mocked in tests)."""

    def get(self, endpoint):
        """Make GET request to API."""
        raise NotImplementedError("Should be mocked")

    def post(self, endpoint, data):
        """Make POST request to API."""
        raise NotImplementedError("Should be mocked")


class UserService:
    """Service that uses APIClient to manage users."""

    def __init__(self, api_client):
        self.api = api_client

    def get_user(self, user_id):
        """Fetch user by ID."""
        response = self.api.get(f"/users/{user_id}")
        if response.get("error"):
            return None
        return response

    def create_user(self, name, email):
        """Create a new user."""
        response = self.api.post("/users", {"name": name, "email": email})
        return response.get("id")

    def is_premium(self, user_id):
        """Check if user has premium status."""
        user = self.get_user(user_id)
        return user and user.get("subscription") == "premium"


# Write your tests below:
def test_get_user_success():
    """Test that get_user returns user data on success."""
    # Your implementation here
    pass


def test_get_user_not_found():
    """Test that get_user returns None when user not found."""
    # Your implementation here
    pass


def test_create_user():
    """Test that create_user calls API and returns new user ID."""
    # Your implementation here
    pass


def test_is_premium_true():
    """Test is_premium returns True for premium users."""
    # Your implementation here
    pass


def test_is_premium_false():
    """Test is_premium returns False for non-premium users."""
    # Your implementation here
    pass


# Run tests
if __name__ == "__main__":
    test_get_user_success()
    test_get_user_not_found()
    test_create_user()
    test_is_premium_true()
    test_is_premium_false()
    print("All tests passed!")''',
            test_cases='''# The tests themselves are the solution - running them verifies correctness
test_get_user_success()
test_get_user_not_found()
test_create_user()
test_is_premium_true()
test_is_premium_false()
print("All tests passed!")''',
            solution='''from unittest.mock import Mock, patch

def test_get_user_success():
    """Test that get_user returns user data on success."""
    mock_api = Mock()
    mock_api.get.return_value = {"id": 1, "name": "Alice", "email": "alice@example.com"}

    service = UserService(mock_api)
    result = service.get_user(1)

    assert result["name"] == "Alice"
    mock_api.get.assert_called_once_with("/users/1")


def test_get_user_not_found():
    """Test that get_user returns None when user not found."""
    mock_api = Mock()
    mock_api.get.return_value = {"error": "Not found"}

    service = UserService(mock_api)
    result = service.get_user(999)

    assert result is None


def test_create_user():
    """Test that create_user calls API and returns new user ID."""
    mock_api = Mock()
    mock_api.post.return_value = {"id": 42, "name": "Bob"}

    service = UserService(mock_api)
    user_id = service.create_user("Bob", "bob@example.com")

    assert user_id == 42
    mock_api.post.assert_called_once_with(
        "/users",
        {"name": "Bob", "email": "bob@example.com"}
    )


def test_is_premium_true():
    """Test is_premium returns True for premium users."""
    mock_api = Mock()
    mock_api.get.return_value = {"id": 1, "subscription": "premium"}

    service = UserService(mock_api)
    assert service.is_premium(1) is True


def test_is_premium_false():
    """Test is_premium returns False for non-premium users."""
    mock_api = Mock()
    mock_api.get.return_value = {"id": 1, "subscription": "free"}

    service = UserService(mock_api)
    assert service.is_premium(1) is False''',
            explanation="""Mocking best practices:

1. **Mock dependencies, not the system under test**: We mock APIClient, test UserService
2. **Configure return values**: `mock.method.return_value = ...`
3. **Assert calls were made**: `assert_called_once_with()`, `assert_called_with()`
4. **Inject mocks**: Pass mock through constructor (dependency injection)

Common Mock methods:
- `return_value`: What the mock returns
- `side_effect`: Raise exception or call function
- `call_args`: Arguments of last call
- `call_count`: Number of times called""",
            follow_up_questions=json.dumps([
                "How would you test exception handling?",
                "What's the difference between Mock and MagicMock?",
                "How would you use @patch decorator instead?",
                "How do you mock async methods?"
            ])
        ),

        # ============ FILE I/O ============
        CodingProblem(
            topic="File I/O",
            difficulty=2,
            time_estimate=15,
            title="Log File Analyzer",
            description="""Implement a log file analyzer that extracts and aggregates information from log lines.

Log format: `[LEVEL] TIMESTAMP - MESSAGE`
Example: `[ERROR] 2024-01-15 10:30:45 - Connection timeout`

Requirements:
- Parse log lines and extract level, timestamp, message
- Count occurrences of each log level
- Find the most common error messages
- Support filtering by log level
- Handle malformed lines gracefully""",
            starter_code='''import re
from collections import Counter
from datetime import datetime

class LogAnalyzer:
    """
    Analyzes log files to extract statistics and patterns.

    Log format: [LEVEL] TIMESTAMP - MESSAGE
    Example: [ERROR] 2024-01-15 10:30:45 - Connection timeout
    """

    def __init__(self):
        self.entries = []

    def parse_line(self, line):
        """
        Parse a single log line.
        Returns dict with level, timestamp, message or None if malformed.
        """
        # Your implementation here
        pass

    def load(self, log_content):
        """
        Load and parse log content (string with multiple lines).
        Skips malformed lines.
        """
        # Your implementation here
        pass

    def count_by_level(self):
        """
        Return dict of log level counts.
        Example: {"INFO": 10, "ERROR": 3, "WARNING": 5}
        """
        # Your implementation here
        pass

    def get_entries(self, level=None):
        """
        Get log entries, optionally filtered by level.
        """
        # Your implementation here
        pass

    def most_common_messages(self, level="ERROR", n=5):
        """
        Get the n most common messages for a given level.
        Returns list of (message, count) tuples.
        """
        # Your implementation here
        pass


# Test your implementation:
# logs = """[INFO] 2024-01-15 10:00:00 - Server started
# [ERROR] 2024-01-15 10:01:00 - Connection failed
# [ERROR] 2024-01-15 10:02:00 - Connection failed
# [WARNING] 2024-01-15 10:03:00 - High memory usage"""
#
# analyzer = LogAnalyzer()
# analyzer.load(logs)
# print(analyzer.count_by_level())''',
            test_cases='''logs = """[INFO] 2024-01-15 10:00:00 - Server started
[ERROR] 2024-01-15 10:01:00 - Connection failed
[ERROR] 2024-01-15 10:02:00 - Connection failed
[WARNING] 2024-01-15 10:03:00 - High memory usage
[INFO] 2024-01-15 10:04:00 - Request received
[ERROR] 2024-01-15 10:05:00 - Database timeout
malformed line without proper format
[DEBUG] 2024-01-15 10:06:00 - Debug info"""

analyzer = LogAnalyzer()
analyzer.load(logs)

# Test 1: Counts by level
counts = analyzer.count_by_level()
assert counts["INFO"] == 2
assert counts["ERROR"] == 3
assert counts["WARNING"] == 1
assert counts["DEBUG"] == 1

# Test 2: Total entries (excluding malformed)
assert len(analyzer.entries) == 7

# Test 3: Filter by level
errors = analyzer.get_entries("ERROR")
assert len(errors) == 3

# Test 4: Most common messages
common = analyzer.most_common_messages("ERROR", n=2)
assert common[0][0] == "Connection failed"
assert common[0][1] == 2

# Test 5: Parse single line
entry = analyzer.parse_line("[INFO] 2024-01-15 10:00:00 - Test message")
assert entry["level"] == "INFO"
assert entry["message"] == "Test message"

# Test 6: Malformed line returns None
assert analyzer.parse_line("not a valid log line") is None

# Test 7: Get all entries
all_entries = analyzer.get_entries()
assert len(all_entries) == 7

print("All tests passed!")''',
            solution='''import re
from collections import Counter
from datetime import datetime

class LogAnalyzer:
    """Analyzes log files to extract statistics and patterns."""

    LOG_PATTERN = r'\\[(\\w+)\\] (\\d{4}-\\d{2}-\\d{2} \\d{2}:\\d{2}:\\d{2}) - (.+)'

    def __init__(self):
        self.entries = []

    def parse_line(self, line):
        """Parse a single log line."""
        match = re.match(self.LOG_PATTERN, line.strip())
        if not match:
            return None

        level, timestamp_str, message = match.groups()
        try:
            timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return None

        return {
            "level": level,
            "timestamp": timestamp,
            "message": message
        }

    def load(self, log_content):
        """Load and parse log content."""
        self.entries = []
        for line in log_content.strip().split('\\n'):
            entry = self.parse_line(line)
            if entry:
                self.entries.append(entry)

    def count_by_level(self):
        """Return dict of log level counts."""
        counter = Counter(e["level"] for e in self.entries)
        return dict(counter)

    def get_entries(self, level=None):
        """Get log entries, optionally filtered by level."""
        if level is None:
            return self.entries
        return [e for e in self.entries if e["level"] == level]

    def most_common_messages(self, level="ERROR", n=5):
        """Get the n most common messages for a given level."""
        messages = [e["message"] for e in self.entries if e["level"] == level]
        return Counter(messages).most_common(n)''',
            explanation="""Key techniques:
1. **Regular expressions**: Pattern matching for structured text
2. **collections.Counter**: Efficient counting and most_common()
3. **datetime parsing**: strptime for timestamp conversion
4. **Graceful error handling**: Return None for unparseable lines

Production considerations:
- Stream processing for large files
- Time range filtering
- Log rotation handling
- Async I/O for multiple files""",
            follow_up_questions=json.dumps([
                "How would you handle streaming for large files?",
                "How would you add time range filtering?",
                "What about different log formats (JSON, syslog)?",
                "How would you implement real-time log monitoring?"
            ])
        ),

        # ============ API DESIGN ============
        # ============ ADDITIONAL PROBLEMS ============

        CodingProblem(
            topic="Decorators",
            difficulty=2,
            time_estimate=15,
            title="Thread-Safe Memoization Cache",
            description="""Create a memoization decorator that caches the results of a function based on its arguments. The implementation must be thread-safe to prevent race conditions during cache population in concurrent environments.

Requirements:
- Cache results based on function arguments
- Use threading.Lock to prevent race conditions
- Handle both positional and keyword arguments
- Use double-checked locking pattern for optimization
- Preserve function metadata with functools.wraps""",
            starter_code='''import threading
from functools import wraps

def thread_safe_memoize(func):
    cache = {}
    lock = threading.Lock()

    @wraps(func)
    def wrapper(*args, **kwargs):
        # Your implementation here
        pass
    return wrapper


# Test your implementation:
@thread_safe_memoize
def expensive_computation(n):
    """Simulate expensive computation."""
    import time
    time.sleep(0.1)
    return n * n''',
            test_cases='''import threading
import time

call_count = 0

@thread_safe_memoize
def slow_square(n):
    global call_count
    call_count += 1
    time.sleep(0.05)
    return n * n

# Test 1: Basic caching works
call_count = 0
assert slow_square(5) == 25
assert slow_square(5) == 25  # Should use cache
assert call_count == 1, f"Expected 1 call, got {call_count}"

# Test 2: Thread safety - multiple threads calling same args
call_count = 0
results = []

def worker():
    results.append(slow_square(10))

threads = [threading.Thread(target=worker) for _ in range(5)]
for t in threads: t.start()
for t in threads: t.join()

assert all(r == 100 for r in results)
assert call_count == 1, f"Expected 1 call with thread safety, got {call_count}"

# Test 3: Preserves metadata
assert slow_square.__name__ == "slow_square"

print("All tests passed!")''',
            solution='''import threading
from functools import wraps

def thread_safe_memoize(func):
    cache = {}
    lock = threading.Lock()

    @wraps(func)
    def wrapper(*args, **kwargs):
        # Create a hashable key from args and kwargs
        key = (args, tuple(sorted(kwargs.items())))

        # Double-checked locking pattern for optimization
        if key not in cache:
            with lock:
                if key not in cache:
                    cache[key] = func(*args, **kwargs)
        return cache[key]
    return wrapper''',
            explanation="""Key concepts:
1. **Thread safety**: Using threading.Lock prevents race conditions
2. **Double-checked locking**: Check cache before and after acquiring lock for performance
3. **Hashable keys**: Convert kwargs to sorted tuple for consistent hashing

The double-checked locking pattern avoids the overhead of acquiring a lock every time after the value is cached. The first check is fast (no lock), and the second check inside the lock ensures thread safety.""",
            follow_up_questions=json.dumps([
                "How does functools.lru_cache handle thread safety?",
                "What happens if the function arguments include non-hashable objects like lists?",
                "How would you add a Time-To-Live (TTL) to the cached entries?"
            ])
        ),

        CodingProblem(
            topic="Decorators",
            difficulty=2,
            time_estimate=20,
            title="Runtime Argument Type Validator",
            description="""Implement a decorator that validates function arguments against their type hints at runtime. If an argument is passed that does not match the annotated type, the decorator should raise a TypeError.

Requirements:
- Use inspect.signature to get function signature
- Validate arguments against type annotations
- Raise TypeError with helpful message for type mismatches
- Skip validation for parameters without annotations
- Preserve function metadata""",
            starter_code='''import inspect
from functools import wraps

def validate_types(func):
    """
    Decorator that validates function arguments against type hints.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Your implementation here
        pass
    return wrapper


# Test your implementation:
@validate_types
def greet(name: str, times: int = 1) -> str:
    return (name + " ") * times''',
            test_cases='''# Test 1: Valid arguments pass
@validate_types
def add(a: int, b: int) -> int:
    return a + b

assert add(2, 3) == 5
assert add(a=2, b=3) == 5

# Test 2: Invalid type raises TypeError
try:
    add("2", 3)
    assert False, "Should have raised TypeError"
except TypeError as e:
    assert "a" in str(e), "Error should mention parameter name"

# Test 3: Works with default values
@validate_types
def repeat(s: str, times: int = 2) -> str:
    return s * times

assert repeat("x") == "xx"
assert repeat("y", 3) == "yyy"

# Test 4: Invalid keyword argument
try:
    repeat("x", times="3")
    assert False, "Should have raised TypeError"
except TypeError:
    pass

# Test 5: Unannotated parameters are not validated
@validate_types
def flexible(a: int, b):
    return a + b

assert flexible(1, "anything") == "1anything"  # b is not validated

# Test 6: Preserves metadata
assert add.__name__ == "add"

print("All tests passed!")''',
            solution='''import inspect
from functools import wraps

def validate_types(func):
    """Decorator that validates function arguments against type hints."""
    sig = inspect.signature(func)

    @wraps(func)
    def wrapper(*args, **kwargs):
        bound_args = sig.bind(*args, **kwargs)
        bound_args.apply_defaults()

        for name, value in bound_args.arguments.items():
            param = sig.parameters[name]
            if param.annotation != inspect.Parameter.empty:
                if not isinstance(value, param.annotation):
                    raise TypeError(
                        f"Argument '{name}' must be {param.annotation.__name__}, "
                        f"got {type(value).__name__}"
                    )
        return func(*args, **kwargs)
    return wrapper''',
            explanation="""Key concepts:
1. **inspect.signature**: Gets the function's signature with parameter info
2. **sig.bind()**: Binds positional and keyword args to parameter names
3. **apply_defaults()**: Fills in default values for missing args
4. **Parameter.empty**: Sentinel for missing annotations

This is the foundation for libraries like Pydantic that do runtime validation.""",
            follow_up_questions=json.dumps([
                "How would you handle complex types from typing module (e.g., List[int])?",
                "Should validation occur in production, or is this primarily a development tool?",
                "How does this impact performance of high-frequency function calls?"
            ])
        ),

        CodingProblem(
            topic="Context Managers",
            difficulty=2,
            time_estimate=15,
            title="Atomic File Write",
            description="""Create a context manager that provides a temporary file for writing. If the block completes successfully, the temporary file should be atomically renamed to the target destination. If it fails, the temporary file should be deleted.

Requirements:
- Create temp file in same directory as target (for same-partition rename)
- On success: atomically rename temp to target
- On failure: delete temp file and re-raise exception
- Use os.replace for atomic rename (POSIX)""",
            starter_code='''import os
import tempfile
from contextlib import contextmanager

@contextmanager
def atomic_write(target_path):
    """
    Context manager for atomic file writes.

    Usage:
        with atomic_write("config.json") as f:
            json.dump(data, f)
        # File is atomically moved to config.json on success
    """
    # Your implementation here
    pass''',
            test_cases='''import os
import tempfile

# Test 1: Successful write creates file
target = tempfile.mktemp(suffix=".txt")
with atomic_write(target) as f:
    f.write("Hello, World!")

assert os.path.exists(target)
with open(target) as f:
    assert f.read() == "Hello, World!"
os.remove(target)

# Test 2: Failed write doesn't create file
target = tempfile.mktemp(suffix=".txt")
try:
    with atomic_write(target) as f:
        f.write("Partial data")
        raise ValueError("Simulated failure")
except ValueError:
    pass

assert not os.path.exists(target), "Target should not exist after failure"

# Test 3: Overwrites existing file atomically
target = tempfile.mktemp(suffix=".txt")
with open(target, "w") as f:
    f.write("Old content")

with atomic_write(target) as f:
    f.write("New content")

with open(target) as f:
    assert f.read() == "New content"
os.remove(target)

print("All tests passed!")''',
            solution='''import os
import tempfile
from contextlib import contextmanager

@contextmanager
def atomic_write(target_path):
    """Context manager for atomic file writes."""
    # Create temp file in the same directory to ensure same-partition rename
    dir_name = os.path.dirname(target_path) or '.'
    temp_fd, temp_path = tempfile.mkstemp(dir=dir_name)
    try:
        with os.fdopen(temp_fd, 'w') as f:
            yield f
        # Atomic rename on success
        os.replace(temp_path, target_path)
    except Exception:
        # Clean up temp file on failure
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise''',
            explanation="""Atomic operations prevent data corruption in the event of a system crash:
1. **Same directory**: Temp file must be on same partition for atomic rename
2. **os.replace**: Atomic on POSIX systems, overwrites target if exists
3. **Cleanup on failure**: Remove temp file if write fails

This pattern is used in databases and config management systems.""",
            follow_up_questions=json.dumps([
                "What happens if the target directory doesn't exist?",
                "How would you handle binary files?",
                "What's the difference between os.rename and os.replace?"
            ])
        ),

        CodingProblem(
            topic="Context Managers",
            difficulty=2,
            time_estimate=15,
            title="Targeted Exception Suppressor",
            description="""Implement a context manager that suppresses specific exceptions. If any other exception is raised, it should propagate normally.

Requirements:
- Accept multiple exception types to suppress
- Return True from __exit__ only for matching exceptions
- Non-matching exceptions should propagate
- Handle exception subclasses correctly""",
            starter_code='''class Suppress:
    """
    Context manager that suppresses specific exceptions.

    Usage:
        with Suppress(ValueError, KeyError):
            int("not a number")  # Suppressed

        with Suppress(ValueError):
            {}["missing"]  # KeyError propagates
    """

    def __init__(self, *exceptions):
        # Your implementation here
        pass

    def __enter__(self):
        # Your implementation here
        pass

    def __exit__(self, exc_type, exc_val, exc_tb):
        # Your implementation here
        pass''',
            test_cases='''# Test 1: Suppresses specified exception
with Suppress(ValueError):
    int("not-an-int")  # Should not raise

# Test 2: Different exception propagates
try:
    with Suppress(ValueError):
        {}["missing"]  # KeyError should propagate
    assert False, "Should have raised KeyError"
except KeyError:
    pass

# Test 3: Multiple exception types
with Suppress(ValueError, KeyError):
    {}["missing"]  # Suppressed

with Suppress(ValueError, KeyError):
    int("bad")  # Suppressed

# Test 4: Subclass exceptions are suppressed
class CustomValueError(ValueError):
    pass

with Suppress(ValueError):
    raise CustomValueError("custom")  # Should be suppressed

# Test 5: No exception - works normally
result = None
with Suppress(ValueError):
    result = 42
assert result == 42

print("All tests passed!")''',
            solution='''class Suppress:
    """Context manager that suppresses specific exceptions."""

    def __init__(self, *exceptions):
        self.exceptions = exceptions

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None and issubclass(exc_type, self.exceptions):
            return True  # Suppress the exception
        return False  # Propagate other exceptions''',
            explanation="""Key concepts:
1. **Return True to suppress**: __exit__ returning truthy suppresses the exception
2. **issubclass**: Handles exception subclasses correctly
3. **Check exc_type first**: It's None when no exception occurred

Note: contextlib.suppress already exists in the standard library for this purpose.""",
            follow_up_questions=json.dumps([
                "How does this compare to contextlib.suppress?",
                "When is suppressing exceptions dangerous in production?",
                "How would you log suppressed exceptions?"
            ])
        ),

        CodingProblem(
            topic="Generators",
            difficulty=2,
            time_estimate=20,
            title="API Pagination Iterator",
            description="""Implement a generator that abstracts away the complexity of a paged API. The generator should yield individual records, automatically fetching the next page of data when the current page is exhausted.

Requirements:
- Yield individual items from paginated API
- Automatically fetch next page when current is exhausted
- Stop when API returns empty or no more pages
- Work lazily (don't prefetch all pages)""",
            starter_code='''def paginated_items(api_client, endpoint, page_size=100):
    """
    Generator that yields items from a paginated API.

    Args:
        api_client: Client with get_page(endpoint, page, size) method
        endpoint: API endpoint to fetch from
        page_size: Number of items per page

    Yields:
        Individual items from all pages

    Assumes api_client.get_page returns:
        {"items": [...], "has_more": bool}
    """
    # Your implementation here
    pass


# Example API client for testing
class MockAPIClient:
    def __init__(self, total_items):
        self.total_items = total_items
        self.calls = 0

    def get_page(self, endpoint, page, size):
        self.calls += 1
        start = (page - 1) * size
        end = min(start + size, self.total_items)
        items = list(range(start, end))
        return {
            "items": items,
            "has_more": end < self.total_items
        }''',
            test_cases='''# Test 1: Fetches all items across pages
client = MockAPIClient(total_items=25)
items = list(paginated_items(client, "/users", page_size=10))
assert items == list(range(25))
assert client.calls == 3  # 10 + 10 + 5 items

# Test 2: Empty API returns empty
client = MockAPIClient(total_items=0)
items = list(paginated_items(client, "/users", page_size=10))
assert items == []
assert client.calls == 1

# Test 3: Lazy evaluation - doesn't fetch all at once
client = MockAPIClient(total_items=100)
gen = paginated_items(client, "/users", page_size=10)
first_item = next(gen)
assert first_item == 0
assert client.calls == 1  # Only fetched first page

# Test 4: Exact page boundary
client = MockAPIClient(total_items=20)
items = list(paginated_items(client, "/users", page_size=10))
assert items == list(range(20))

print("All tests passed!")''',
            solution='''def paginated_items(api_client, endpoint, page_size=100):
    """Generator that yields items from a paginated API."""
    page = 1
    while True:
        response = api_client.get_page(endpoint, page, page_size)
        items = response.get("items", [])

        if not items:
            break

        for item in items:
            yield item

        if not response.get("has_more", False):
            break

        page += 1''',
            explanation="""This pattern transforms batch-based retrieval into a seamless stream:
1. **Lazy fetching**: Only fetches pages as needed
2. **Abstraction**: Caller doesn't need to know about pagination
3. **Memory efficient**: Yields items one at a time

This is commonly used for database cursors, API clients, and data pipelines.""",
            follow_up_questions=json.dumps([
                "How would you add retry logic for failed page fetches?",
                "How would you implement this as an async generator?",
                "What if the API uses cursor-based pagination instead of page numbers?"
            ])
        ),

        CodingProblem(
            topic="Generators",
            difficulty=3,
            time_estimate=25,
            title="Generator Pipeline for Data Processing",
            description="""Build a pipeline using multiple generators for text processing. Demonstrate generator chaining where each step processes data lazily.

Requirements:
- line_reader(filename): yields stripped lines from file
- filter_pattern(lines, pattern): yields lines matching regex
- transform_upper(lines): yields uppercased lines
- Compose them into a reusable pipeline
- All steps must be lazy (process one item at a time)""",
            starter_code='''import re

def line_reader(filename):
    """Yield non-empty stripped lines from a file."""
    # Your implementation here
    pass

def filter_pattern(lines, pattern):
    """Yield only lines matching the regex pattern."""
    # Your implementation here
    pass

def transform_upper(lines):
    """Yield uppercased lines."""
    # Your implementation here
    pass

def create_pipeline(filename, pattern):
    """Create a composed pipeline of generators."""
    # Your implementation here
    pass''',
            test_cases='''import tempfile
import os

# Create test file
content = """INFO: Server started
DEBUG: Connection opened
ERROR: Failed to connect
INFO: Request received
DEBUG: Processing request
ERROR: Timeout occurred
"""

with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.log') as f:
    f.write(content)
    test_file = f.name

# Test 1: line_reader yields non-empty lines
lines = list(line_reader(test_file))
assert len(lines) == 6
assert all(line.strip() == line for line in lines)

# Test 2: filter_pattern works
lines = line_reader(test_file)
errors = list(filter_pattern(lines, r'^ERROR:'))
assert len(errors) == 2
assert all('ERROR:' in line for line in errors)

# Test 3: Pipeline composition
pipeline = create_pipeline(test_file, r'^ERROR:')
results = list(pipeline)
assert results == ['ERROR: FAILED TO CONNECT', 'ERROR: TIMEOUT OCCURRED']

# Test 4: Lazy evaluation
lines = line_reader(test_file)
filtered = filter_pattern(lines, r'^INFO:')
# Not consumed yet - should work
first = next(filtered)
assert 'INFO:' in first

os.remove(test_file)
print("All tests passed!")''',
            solution='''import re

def line_reader(filename):
    """Yield non-empty stripped lines from a file."""
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                yield line

def filter_pattern(lines, pattern):
    """Yield only lines matching the regex pattern."""
    regex = re.compile(pattern)
    for line in lines:
        if regex.search(line):
            yield line

def transform_upper(lines):
    """Yield uppercased lines."""
    for line in lines:
        yield line.upper()

def create_pipeline(filename, pattern):
    """Create a composed pipeline of generators."""
    lines = line_reader(filename)
    filtered = filter_pattern(lines, pattern)
    transformed = transform_upper(filtered)
    return transformed''',
            explanation="""Generator chaining creates modular, memory-efficient pipelines:
1. **Composability**: Each step is independently testable
2. **Memory efficiency**: Only one line in memory at a time
3. **Lazy evaluation**: No work done until items are consumed

This pattern is the foundation of tools like Apache Beam and data processing frameworks.""",
            follow_up_questions=json.dumps([
                "How would you add error handling to the pipeline?",
                "How could you parallelize processing across multiple files?",
                "What's the difference between this and using map/filter functions?"
            ])
        ),

        CodingProblem(
            topic="OOP Design",
            difficulty=2,
            time_estimate=20,
            title="Value Object with Equality and Hashing",
            description="""Create a Point class that represents a 2D coordinate. Implement the necessary magic methods to make instances immutable, comparable for equality, and usable as keys in a dictionary.

Requirements:
- Attributes x and y should be read-only (use properties)
- Two Points are equal if x and y are equal
- Points must be hashable (usable as dict keys)
- Implement __repr__ for debugging""",
            starter_code='''class Point:
    """
    Immutable 2D point that can be used as a dictionary key.

    Usage:
        p1 = Point(1, 2)
        p2 = Point(1, 2)
        assert p1 == p2
        assert hash(p1) == hash(p2)

        d = {p1: "origin"}
        assert d[p2] == "origin"
    """

    def __init__(self, x, y):
        # Your implementation here
        pass

    # Add properties, __eq__, __hash__, __repr__''',
            test_cases='''# Test 1: Basic creation and access
p = Point(3, 4)
assert p.x == 3
assert p.y == 4

# Test 2: Immutability (should raise AttributeError)
try:
    p.x = 5
    assert False, "Should not allow modification"
except AttributeError:
    pass

# Test 3: Equality
p1 = Point(1, 2)
p2 = Point(1, 2)
p3 = Point(1, 3)
assert p1 == p2
assert p1 != p3

# Test 4: Hashing and dict usage
d = {Point(0, 0): "origin", Point(1, 0): "unit_x"}
assert d[Point(0, 0)] == "origin"
assert d[Point(1, 0)] == "unit_x"

# Test 5: Set usage
points = {Point(1, 1), Point(1, 1), Point(2, 2)}
assert len(points) == 2

# Test 6: repr
p = Point(3, 4)
assert "Point" in repr(p)
assert "3" in repr(p) and "4" in repr(p)

# Test 7: Not equal to non-Point
assert Point(1, 2) != (1, 2)
assert Point(1, 2) != [1, 2]

print("All tests passed!")''',
            solution='''class Point:
    """Immutable 2D point that can be used as a dictionary key."""

    def __init__(self, x, y):
        self._x = x
        self._y = y

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"''',
            explanation="""Key concepts for value objects:
1. **Immutability**: Use properties without setters
2. **__eq__**: Return NotImplemented for incompatible types
3. **__hash__**: Must be consistent with __eq__
4. **Tuple hashing**: hash((x, y)) is a common pattern

Note: dataclasses with frozen=True can automate this.""",
            follow_up_questions=json.dumps([
                "How would you implement this with dataclasses?",
                "What happens if you define __eq__ but not __hash__?",
                "How would you add arithmetic operations like __add__?"
            ])
        ),

        CodingProblem(
            topic="OOP Design",
            difficulty=2,
            time_estimate=20,
            title="Base Class for Automated Data Validation",
            description="""Build a base class where subclasses can define type hints for their attributes. On initialization, the base class should automatically validate that the passed arguments match the types specified in the hints.

Requirements:
- Use __annotations__ to get type hints
- Validate kwargs against annotated types
- Raise TypeError for type mismatches
- Allow subclasses to define their own fields""",
            starter_code='''class ValidatedModel:
    """
    Base class that validates kwargs against type annotations.

    Usage:
        class User(ValidatedModel):
            name: str
            age: int

        user = User(name="Alice", age=30)  # OK
        user = User(name="Alice", age="30")  # TypeError
    """

    def __init__(self, **kwargs):
        # Your implementation here
        pass


# Example subclass
class User(ValidatedModel):
    name: str
    age: int''',
            test_cases='''# Test 1: Valid arguments work
class Person(ValidatedModel):
    name: str
    age: int

p = Person(name="Alice", age=30)
assert p.name == "Alice"
assert p.age == 30

# Test 2: Invalid type raises TypeError
try:
    Person(name="Bob", age="thirty")
    assert False, "Should raise TypeError"
except TypeError as e:
    assert "age" in str(e)

# Test 3: Missing field doesn't raise (just not set)
class OptionalFields(ValidatedModel):
    required: str
    optional: int

obj = OptionalFields(required="hello")
assert obj.required == "hello"
assert not hasattr(obj, 'optional')

# Test 4: Works with multiple classes
class Product(ValidatedModel):
    name: str
    price: float

prod = Product(name="Widget", price=9.99)
assert prod.name == "Widget"
assert prod.price == 9.99

# Test 5: Subclass inheritance
class Employee(Person):
    department: str

emp = Employee(name="Carol", age=25, department="Engineering")
assert emp.name == "Carol"
assert emp.department == "Engineering"

print("All tests passed!")''',
            solution='''class ValidatedModel:
    """Base class that validates kwargs against type annotations."""

    def __init__(self, **kwargs):
        # Get all annotations including from parent classes
        hints = {}
        for cls in type(self).__mro__:
            hints.update(getattr(cls, '__annotations__', {}))

        for name, expected_type in hints.items():
            if name in kwargs:
                value = kwargs[name]
                if not isinstance(value, expected_type):
                    raise TypeError(
                        f"Attribute '{name}' expected {expected_type.__name__}, "
                        f"got {type(value).__name__}"
                    )
                setattr(self, name, value)''',
            explanation="""This pattern is the foundation of Pydantic:
1. **__annotations__**: Dictionary of name -> type for annotated attributes
2. **MRO traversal**: Get annotations from parent classes too
3. **isinstance validation**: Check types at runtime

This enables declarative data models with automatic validation.""",
            follow_up_questions=json.dumps([
                "How would you handle Optional types?",
                "How does Pydantic extend this concept?",
                "Should validation run automatically, or be opt-in?"
            ])
        ),

        CodingProblem(
            topic="OOP Design",
            difficulty=3,
            time_estimate=25,
            title="Order State Machine",
            description="""Design a state machine using classes for an Order system. States are: NEW, PAID, SHIPPED, CANCELLED. Define valid transitions and ensure an error is raised for invalid ones.

Requirements:
- Order starts in NEW state
- Valid transitions: NEW->PAID, PAID->SHIPPED, NEW->CANCELLED, PAID->CANCELLED
- Invalid transitions raise ValueError
- Implement methods: pay(), ship(), cancel()""",
            starter_code='''class Order:
    """
    Order with state machine for lifecycle management.

    Valid transitions:
        NEW -> PAID (via pay())
        PAID -> SHIPPED (via ship())
        NEW -> CANCELLED (via cancel())
        PAID -> CANCELLED (via cancel())
    """

    VALID_TRANSITIONS = {
        'NEW': ['PAID', 'CANCELLED'],
        'PAID': ['SHIPPED', 'CANCELLED'],
        'SHIPPED': [],
        'CANCELLED': [],
    }

    def __init__(self):
        # Your implementation here
        pass

    def pay(self):
        # Your implementation here
        pass

    def ship(self):
        # Your implementation here
        pass

    def cancel(self):
        # Your implementation here
        pass''',
            test_cases='''# Test 1: Initial state is NEW
order = Order()
assert order.state == 'NEW'

# Test 2: Valid transition NEW -> PAID
order = Order()
order.pay()
assert order.state == 'PAID'

# Test 3: Valid transition PAID -> SHIPPED
order = Order()
order.pay()
order.ship()
assert order.state == 'SHIPPED'

# Test 4: Valid transition NEW -> CANCELLED
order = Order()
order.cancel()
assert order.state == 'CANCELLED'

# Test 5: Valid transition PAID -> CANCELLED
order = Order()
order.pay()
order.cancel()
assert order.state == 'CANCELLED'

# Test 6: Invalid transition SHIPPED -> anything
order = Order()
order.pay()
order.ship()
try:
    order.cancel()
    assert False, "Should raise ValueError"
except ValueError:
    pass

# Test 7: Invalid transition NEW -> SHIPPED
order = Order()
try:
    order.ship()
    assert False, "Should raise ValueError"
except ValueError:
    pass

# Test 8: Can't pay twice
order = Order()
order.pay()
try:
    order.pay()
    assert False, "Should raise ValueError"
except ValueError:
    pass

print("All tests passed!")''',
            solution='''class Order:
    """Order with state machine for lifecycle management."""

    VALID_TRANSITIONS = {
        'NEW': ['PAID', 'CANCELLED'],
        'PAID': ['SHIPPED', 'CANCELLED'],
        'SHIPPED': [],
        'CANCELLED': [],
    }

    def __init__(self):
        self.state = 'NEW'

    def _transition(self, target_state, action_name):
        """Helper to validate and perform state transition."""
        if target_state not in self.VALID_TRANSITIONS.get(self.state, []):
            raise ValueError(
                f"Cannot {action_name} order: invalid transition from "
                f"{self.state} to {target_state}"
            )
        self.state = target_state

    def pay(self):
        self._transition('PAID', 'pay')

    def ship(self):
        self._transition('SHIPPED', 'ship')

    def cancel(self):
        self._transition('CANCELLED', 'cancel')''',
            explanation="""State machine design patterns:
1. **Transition table**: Define valid transitions declaratively
2. **Single transition method**: Centralize validation logic
3. **Descriptive errors**: Include current state and target in message

This pattern is used in workflow engines, order management, and game development.""",
            follow_up_questions=json.dumps([
                "How would you add logging for state transitions?",
                "How would you make the transition rules data-driven (from config)?",
                "How would you implement callbacks/hooks for state changes?"
            ])
        ),

        CodingProblem(
            topic="Data Processing",
            difficulty=2,
            time_estimate=25,
            title="Robust CSV Column Sum with Error Handling",
            description="""Implement a function that reads a CSV file, calculates the sum of a specific column, and handles cases where rows might contain malformed data or missing values without crashing.

Requirements:
- Skip header row
- Handle missing values (empty strings)
- Handle non-numeric values gracefully
- Return both the sum and a list of error rows
- Use csv.DictReader for robustness""",
            starter_code='''import csv
from typing import Tuple, List

def sum_column(file_path: str, column_name: str) -> Tuple[float, List[str]]:
    """
    Sum a numeric column in a CSV file, handling errors gracefully.

    Args:
        file_path: Path to CSV file
        column_name: Name of column to sum

    Returns:
        Tuple of (sum, list of error row descriptions)

    Example:
        total, errors = sum_column("data.csv", "amount")
        print(f"Total: {total}, Errors: {len(errors)}")
    """
    # Your implementation here
    pass''',
            test_cases='''import tempfile
import os

# Create test CSV
csv_content = """id,name,amount
1,Alice,100.50
2,Bob,abc
3,Charlie,
4,Diana,200.25
5,Eve,50
"""

with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
    f.write(csv_content)
    test_file = f.name

# Test 1: Calculates correct sum
total, errors = sum_column(test_file, "amount")
assert abs(total - 350.75) < 0.01, f"Expected 350.75, got {total}"

# Test 2: Reports errors correctly
assert len(errors) == 2, f"Expected 2 errors, got {len(errors)}"

# Test 3: Handles empty file
empty_content = """id,amount
"""
with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
    f.write(empty_content)
    empty_file = f.name

total, errors = sum_column(empty_file, "amount")
assert total == 0
assert len(errors) == 0

# Test 4: Handles missing column
csv_with_missing = """id,amount
1,100
2,
3,200
"""
with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
    f.write(csv_with_missing)
    missing_file = f.name

total, errors = sum_column(missing_file, "amount")
assert total == 300
assert len(errors) == 1

# Cleanup
os.remove(test_file)
os.remove(empty_file)
os.remove(missing_file)

print("All tests passed!")''',
            solution='''import csv
from typing import Tuple, List

def sum_column(file_path: str, column_name: str) -> Tuple[float, List[str]]:
    """Sum a numeric column in a CSV file, handling errors gracefully."""
    total = 0.0
    errors: List[str] = []

    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row_num, row in enumerate(reader, start=2):  # Start at 2 (after header)
            try:
                value = row.get(column_name, '')
                if value.strip() == '':
                    errors.append(f"Row {row_num}: empty value")
                    continue
                total += float(value)
            except (ValueError, TypeError) as e:
                errors.append(f"Row {row_num}: {value!r} is not a valid number")

    return total, errors''',
            explanation="""Defensive CSV processing:
1. **csv.DictReader**: Handles column order changes automatically
2. **Explicit error collection**: Don't fail on bad rows
3. **Row numbers**: Track which rows failed for debugging
4. **Type coercion**: Handle various numeric formats

This pattern is essential for ETL pipelines processing real-world data.""",
            follow_up_questions=json.dumps([
                "How would you handle different encodings (UTF-8, Latin-1)?",
                "How would you process a multi-gigabyte CSV?",
                "What if you need to validate multiple columns?"
            ])
        ),

        CodingProblem(
            topic="Data Processing",
            difficulty=2,
            time_estimate=20,
            title="INI-Style Config File Parser",
            description="""Create a parser for a simple INI-style configuration file that supports comments (starting with #) and sections (e.g., [database]).

Requirements:
- Support [section] headers
- Support key=value pairs
- Support # comments (ignore these lines)
- Handle whitespace around keys and values
- Handle lines without sections (global config)""",
            starter_code='''def parse_config(file_path: str) -> dict:
    """
    Parse an INI-style configuration file.

    Format:
        # Comment
        global_key = value

        [section]
        key = value

    Returns:
        {
            "global_key": "value",
            "section": {"key": "value"}
        }
    """
    # Your implementation here
    pass''',
            test_cases='''import tempfile
import os

config_content = """
# Database configuration
debug = true

[database]
host = localhost
port = 5432
name = myapp

[logging]
level = INFO
# file = /var/log/app.log
"""

with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.ini') as f:
    f.write(config_content)
    config_file = f.name

# Test 1: Parse global values
config = parse_config(config_file)
assert config.get('debug') == 'true'

# Test 2: Parse section values
assert 'database' in config
assert config['database']['host'] == 'localhost'
assert config['database']['port'] == '5432'

# Test 3: Multiple sections
assert 'logging' in config
assert config['logging']['level'] == 'INFO'

# Test 4: Comments are ignored
assert 'file' not in config.get('logging', {})

# Test 5: Handles values with = sign
eq_content = """
[section]
url = http://example.com?foo=bar
"""
with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.ini') as f:
    f.write(eq_content)
    eq_file = f.name

config = parse_config(eq_file)
assert config['section']['url'] == 'http://example.com?foo=bar'

os.remove(config_file)
os.remove(eq_file)

print("All tests passed!")''',
            solution='''def parse_config(file_path: str) -> dict:
    """Parse an INI-style configuration file."""
    config = {}
    current_section = None

    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()

            # Skip empty lines and comments
            if not line or line.startswith('#'):
                continue

            # Section header
            if line.startswith('[') and line.endswith(']'):
                current_section = line[1:-1]
                config[current_section] = {}
                continue

            # Key-value pair
            if '=' in line:
                key, value = line.split('=', 1)  # Split only on first =
                key = key.strip()
                value = value.strip()

                if current_section:
                    config[current_section][key] = value
                else:
                    config[key] = value

    return config''',
            explanation="""Config parsing techniques:
1. **split('=', 1)**: Only split on first = to handle values with =
2. **State tracking**: current_section tracks which section we're in
3. **Whitespace handling**: Strip both keys and values
4. **Global values**: Support keys outside any section

Note: configparser in the standard library provides more features.""",
            follow_up_questions=json.dumps([
                "How would you add type coercion (bool, int)?",
                "How would you handle multi-line values?",
                "How does configparser differ from this implementation?"
            ])
        ),

        CodingProblem(
            topic="Data Structures",
            difficulty=2,
            time_estimate=20,
            title="Priority Queue Wrapper",
            description="""Implement a wrapper class around heapq that allows pushing objects with a specific priority. The object with the lowest priority value should be returned first.

Requirements:
- Push items with associated priority
- Pop returns item with lowest priority
- Handle items with same priority (use insertion order as tiebreaker)
- Support peek operation""",
            starter_code='''import heapq

class PriorityQueue:
    """
    Priority queue where lower priority values are returned first.

    Usage:
        pq = PriorityQueue()
        pq.push("task1", priority=3)
        pq.push("task2", priority=1)
        pq.push("task3", priority=2)

        pq.pop()  # Returns "task2" (priority 1)
        pq.pop()  # Returns "task3" (priority 2)
    """

    def __init__(self):
        # Your implementation here
        pass

    def push(self, item, priority):
        # Your implementation here
        pass

    def pop(self):
        # Your implementation here
        pass

    def peek(self):
        # Your implementation here
        pass

    def __len__(self):
        # Your implementation here
        pass''',
            test_cases='''# Test 1: Basic priority ordering
pq = PriorityQueue()
pq.push("low", priority=3)
pq.push("high", priority=1)
pq.push("medium", priority=2)

assert pq.pop() == "high"
assert pq.pop() == "medium"
assert pq.pop() == "low"

# Test 2: Same priority uses insertion order
pq = PriorityQueue()
pq.push("first", priority=1)
pq.push("second", priority=1)
pq.push("third", priority=1)

assert pq.pop() == "first"
assert pq.pop() == "second"
assert pq.pop() == "third"

# Test 3: Peek doesn't remove item
pq = PriorityQueue()
pq.push("item", priority=1)
assert pq.peek() == "item"
assert pq.peek() == "item"  # Still there
assert len(pq) == 1

# Test 4: Length tracking
pq = PriorityQueue()
assert len(pq) == 0
pq.push("a", 1)
pq.push("b", 2)
assert len(pq) == 2
pq.pop()
assert len(pq) == 1

# Test 5: Works with various types
pq = PriorityQueue()
pq.push({"name": "task"}, priority=1)
pq.push([1, 2, 3], priority=2)
assert pq.pop() == {"name": "task"}

print("All tests passed!")''',
            solution='''import heapq

class PriorityQueue:
    """Priority queue where lower priority values are returned first."""

    def __init__(self):
        self._heap = []
        self._index = 0  # Tiebreaker for same priority

    def push(self, item, priority):
        # Use (priority, index, item) to handle equal priorities
        heapq.heappush(self._heap, (priority, self._index, item))
        self._index += 1

    def pop(self):
        if not self._heap:
            raise IndexError("pop from empty priority queue")
        return heapq.heappop(self._heap)[2]  # Return just the item

    def peek(self):
        if not self._heap:
            raise IndexError("peek at empty priority queue")
        return self._heap[0][2]

    def __len__(self):
        return len(self._heap)''',
            explanation="""Key insights for priority queues:
1. **Tuple comparison**: (priority, index, item) compares priority first
2. **Index tiebreaker**: Ensures stable ordering for equal priorities
3. **heapq is a min-heap**: Lowest value comes out first

The index prevents comparison of items that might not be comparable (like dicts).""",
            follow_up_questions=json.dumps([
                "How would you implement a max-heap (highest priority first)?",
                "How would you add a 'decrease priority' operation?",
                "What's the time complexity of push and pop?"
            ])
        ),

        CodingProblem(
            topic="Data Structures",
            difficulty=3,
            time_estimate=30,
            title="Trie for Autocomplete",
            description="""Implement a Trie (Prefix Tree) that supports insert(word) and search_prefix(prefix) returning all words that start with that prefix.

Requirements:
- insert(word): Add a word to the trie
- search(word): Check if exact word exists
- starts_with(prefix): Check if any word starts with prefix
- autocomplete(prefix): Return all words starting with prefix""",
            starter_code='''class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    """
    Trie (Prefix Tree) for efficient string operations.

    Usage:
        trie = Trie()
        trie.insert("apple")
        trie.insert("app")
        trie.insert("application")

        trie.search("app")  # True
        trie.starts_with("app")  # True
        trie.autocomplete("app")  # ["app", "apple", "application"]
    """

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        # Your implementation here
        pass

    def search(self, word: str) -> bool:
        # Your implementation here
        pass

    def starts_with(self, prefix: str) -> bool:
        # Your implementation here
        pass

    def autocomplete(self, prefix: str) -> list:
        # Your implementation here
        pass''',
            test_cases='''# Test 1: Insert and search
trie = Trie()
trie.insert("apple")
assert trie.search("apple") == True
assert trie.search("app") == False

# Test 2: Prefix check
assert trie.starts_with("app") == True
assert trie.starts_with("apl") == False

# Test 3: Insert prefix as word
trie.insert("app")
assert trie.search("app") == True

# Test 4: Autocomplete
trie = Trie()
words = ["apple", "app", "application", "apt", "banana"]
for word in words:
    trie.insert(word)

results = trie.autocomplete("app")
assert set(results) == {"apple", "app", "application"}

results = trie.autocomplete("apt")
assert results == ["apt"]

results = trie.autocomplete("xyz")
assert results == []

# Test 5: Empty prefix returns all words
results = trie.autocomplete("")
assert set(results) == set(words)

# Test 6: Case sensitivity
trie = Trie()
trie.insert("Hello")
assert trie.search("Hello") == True
assert trie.search("hello") == False

print("All tests passed!")''',
            solution='''class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    """Trie (Prefix Tree) for efficient string operations."""

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def _find_node(self, prefix: str) -> TrieNode:
        """Find the node corresponding to the prefix."""
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def search(self, word: str) -> bool:
        node = self._find_node(word)
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None

    def autocomplete(self, prefix: str) -> list:
        results = []
        node = self._find_node(prefix)
        if node is None:
            return results

        def dfs(current_node, current_word):
            if current_node.is_end_of_word:
                results.append(current_word)
            for char, child_node in current_node.children.items():
                dfs(child_node, current_word + char)

        dfs(node, prefix)
        return results''',
            explanation="""Trie structure is optimal for prefix operations:
1. **O(L) insert/search**: L is the length of the word
2. **Shared prefixes**: Memory efficient for similar words
3. **DFS for autocomplete**: Traverse all descendants

Used in: autocomplete systems, spell checkers, IP routing tables.""",
            follow_up_questions=json.dumps([
                "How would you add word frequency for ranking autocomplete results?",
                "How would you implement delete?",
                "What's the space complexity compared to a hash set?"
            ])
        ),

        CodingProblem(
            topic="Data Structures",
            difficulty=3,
            time_estimate=30,
            title="In-Memory Key-Value Store with TTL",
            description="""Design a data store that supports set(key, value, ttl) where ttl is seconds from now. get(key) should return the value if it hasn't expired, otherwise return None.

Requirements:
- set(key, value, ttl): Store value with expiration
- get(key): Return value if not expired, None otherwise
- delete(key): Remove key
- Lazy deletion on get (remove expired keys when accessed)""",
            starter_code='''import time

class TTLStore:
    """
    Key-value store with Time-To-Live for entries.

    Usage:
        store = TTLStore()
        store.set("session", "abc123", ttl=60)  # Expires in 60 seconds
        store.get("session")  # Returns "abc123"
        # After 60 seconds...
        store.get("session")  # Returns None
    """

    def __init__(self):
        # Your implementation here
        pass

    def set(self, key, value, ttl):
        # Your implementation here
        pass

    def get(self, key):
        # Your implementation here
        pass

    def delete(self, key):
        # Your implementation here
        pass

    def __len__(self):
        # Your implementation here
        pass''',
            test_cases='''import time

# Test 1: Basic set and get
store = TTLStore()
store.set("key1", "value1", ttl=10)
assert store.get("key1") == "value1"

# Test 2: Non-existent key returns None
assert store.get("nonexistent") is None

# Test 3: Expired key returns None
store.set("temp", "data", ttl=0.1)
time.sleep(0.15)
assert store.get("temp") is None

# Test 4: Update existing key
store.set("key1", "new_value", ttl=10)
assert store.get("key1") == "new_value"

# Test 5: Delete key
store.set("to_delete", "value", ttl=10)
store.delete("to_delete")
assert store.get("to_delete") is None

# Test 6: Length counts only valid keys
store = TTLStore()
store.set("a", 1, ttl=10)
store.set("b", 2, ttl=0.1)
store.set("c", 3, ttl=10)
time.sleep(0.15)
# "b" is expired but might still be in data until accessed
store.get("b")  # Trigger lazy deletion
assert len(store) == 2

# Test 7: Works with various value types
store = TTLStore()
store.set("list", [1, 2, 3], ttl=10)
store.set("dict", {"a": 1}, ttl=10)
assert store.get("list") == [1, 2, 3]
assert store.get("dict") == {"a": 1}

print("All tests passed!")''',
            solution='''import time

class TTLStore:
    """Key-value store with Time-To-Live for entries."""

    def __init__(self):
        self._data = {}  # key -> (value, expiry_time)

    def set(self, key, value, ttl):
        expiry = time.time() + ttl
        self._data[key] = (value, expiry)

    def get(self, key):
        if key not in self._data:
            return None

        value, expiry = self._data[key]
        if time.time() > expiry:
            # Lazy deletion
            del self._data[key]
            return None

        return value

    def delete(self, key):
        self._data.pop(key, None)

    def __len__(self):
        # Count only non-expired keys
        now = time.time()
        return sum(1 for _, (_, expiry) in self._data.items() if expiry > now)''',
            explanation="""TTL store design patterns:
1. **Lazy deletion**: Remove expired keys only when accessed
2. **Expiry timestamp**: Store absolute time, not relative TTL
3. **Tuple storage**: (value, expiry) in single dict entry

Alternative: Background thread for periodic cleanup of expired keys.
This pattern is used in Redis, Memcached, and session stores.""",
            follow_up_questions=json.dumps([
                "How would you implement a background cleanup thread?",
                "How would you add persistence (save to disk)?",
                "What's the trade-off between lazy deletion and active expiration?"
            ])
        ),

        CodingProblem(
            topic="Data Structures",
            difficulty=2,
            time_estimate=20,
            title="Fixed-Size Circular Buffer",
            description="""Implement a circular buffer with a fixed capacity. If the buffer is full, new elements should overwrite the oldest ones.

Requirements:
- Fixed capacity set at initialization
- append(item): Add item, overwrite oldest if full
- get_all(): Return all items in order (oldest to newest)
- Support len() and iteration""",
            starter_code='''class CircularBuffer:
    """
    Fixed-size buffer that overwrites oldest items when full.

    Usage:
        buf = CircularBuffer(3)
        buf.append(1)
        buf.append(2)
        buf.append(3)
        buf.append(4)  # Overwrites 1
        buf.get_all()  # Returns [2, 3, 4]
    """

    def __init__(self, capacity):
        # Your implementation here
        pass

    def append(self, item):
        # Your implementation here
        pass

    def get_all(self):
        # Your implementation here
        pass

    def __len__(self):
        # Your implementation here
        pass

    def __iter__(self):
        # Your implementation here
        pass''',
            test_cases='''# Test 1: Basic append and get_all
buf = CircularBuffer(3)
buf.append(1)
buf.append(2)
assert buf.get_all() == [1, 2]

# Test 2: Buffer fills up
buf.append(3)
assert buf.get_all() == [1, 2, 3]

# Test 3: Overwrites oldest when full
buf.append(4)
assert buf.get_all() == [2, 3, 4]

buf.append(5)
buf.append(6)
assert buf.get_all() == [4, 5, 6]

# Test 4: Length tracking
buf = CircularBuffer(5)
assert len(buf) == 0
buf.append(1)
buf.append(2)
assert len(buf) == 2
buf.append(3)
buf.append(4)
buf.append(5)
assert len(buf) == 5
buf.append(6)  # Overwrite
assert len(buf) == 5

# Test 5: Iteration
buf = CircularBuffer(3)
buf.append('a')
buf.append('b')
buf.append('c')
assert list(buf) == ['a', 'b', 'c']

# Test 6: Single element buffer
buf = CircularBuffer(1)
buf.append(1)
buf.append(2)
buf.append(3)
assert buf.get_all() == [3]

print("All tests passed!")''',
            solution='''class CircularBuffer:
    """Fixed-size buffer that overwrites oldest items when full."""

    def __init__(self, capacity):
        self._buffer = [None] * capacity
        self._capacity = capacity
        self._head = 0  # Index of oldest element
        self._size = 0

    def append(self, item):
        # Calculate write position
        write_pos = (self._head + self._size) % self._capacity
        self._buffer[write_pos] = item

        if self._size == self._capacity:
            # Buffer is full, move head forward (oldest is overwritten)
            self._head = (self._head + 1) % self._capacity
        else:
            self._size += 1

    def get_all(self):
        return [self._buffer[(self._head + i) % self._capacity]
                for i in range(self._size)]

    def __len__(self):
        return self._size

    def __iter__(self):
        for i in range(self._size):
            yield self._buffer[(self._head + i) % self._capacity]''',
            explanation="""Circular buffer implementation:
1. **Modulo arithmetic**: % capacity handles index wrapping
2. **Head pointer**: Tracks the oldest element position
3. **Pre-allocated array**: Fixed size, no reallocation

Used in: streaming data, log rotation, audio/video buffers.""",
            follow_up_questions=json.dumps([
                "How would you add a pop() method that removes the oldest element?",
                "What's the advantage over collections.deque with maxlen?",
                "How would you make this thread-safe?"
            ])
        ),

        CodingProblem(
            topic="Concurrency",
            difficulty=2,
            time_estimate=20,
            title="Thread-Safe Atomic Counter",
            description="""Implement a counter class that can be safely incremented by multiple threads simultaneously without losing counts due to race conditions.

Requirements:
- increment(): Safely add 1 to counter
- decrement(): Safely subtract 1 from counter
- get_value(): Return current count
- Must be thread-safe""",
            starter_code='''import threading

class AtomicCounter:
    """
    Thread-safe counter that can be used from multiple threads.

    Usage:
        counter = AtomicCounter()
        # In multiple threads:
        counter.increment()
        counter.decrement()
        print(counter.get_value())
    """

    def __init__(self, initial_value=0):
        # Your implementation here
        pass

    def increment(self):
        # Your implementation here
        pass

    def decrement(self):
        # Your implementation here
        pass

    def get_value(self):
        # Your implementation here
        pass''',
            test_cases='''import threading

# Test 1: Basic operations
counter = AtomicCounter()
counter.increment()
counter.increment()
assert counter.get_value() == 2

counter.decrement()
assert counter.get_value() == 1

# Test 2: Initial value
counter = AtomicCounter(initial_value=10)
assert counter.get_value() == 10

# Test 3: Thread safety - many increments
counter = AtomicCounter()
num_threads = 10
increments_per_thread = 1000

def worker():
    for _ in range(increments_per_thread):
        counter.increment()

threads = [threading.Thread(target=worker) for _ in range(num_threads)]
for t in threads:
    t.start()
for t in threads:
    t.join()

expected = num_threads * increments_per_thread
assert counter.get_value() == expected, f"Expected {expected}, got {counter.get_value()}"

# Test 4: Mixed increment and decrement
counter = AtomicCounter(initial_value=5000)

def inc_worker():
    for _ in range(1000):
        counter.increment()

def dec_worker():
    for _ in range(1000):
        counter.decrement()

threads = [threading.Thread(target=inc_worker) for _ in range(5)]
threads += [threading.Thread(target=dec_worker) for _ in range(5)]

for t in threads:
    t.start()
for t in threads:
    t.join()

# 5 threads increment 1000 each, 5 threads decrement 1000 each = net 0
assert counter.get_value() == 5000

print("All tests passed!")''',
            solution='''import threading

class AtomicCounter:
    """Thread-safe counter that can be used from multiple threads."""

    def __init__(self, initial_value=0):
        self._value = initial_value
        self._lock = threading.Lock()

    def increment(self):
        with self._lock:
            self._value += 1

    def decrement(self):
        with self._lock:
            self._value -= 1

    def get_value(self):
        with self._lock:
            return self._value''',
            explanation="""Why locking is needed:
- `value += 1` is NOT atomic in Python
- It's actually: read -> increment -> write
- Two threads can read the same value before either writes

The lock ensures only one thread modifies the counter at a time.""",
            follow_up_questions=json.dumps([
                "Why isn't value += 1 atomic despite the GIL?",
                "When would you use RLock instead of Lock?",
                "How would you implement this for multiprocessing?"
            ])
        ),

        CodingProblem(
            topic="Concurrency",
            difficulty=3,
            time_estimate=30,
            title="Producer-Consumer with Thread Pool",
            description="""Implement a producer-consumer pattern where multiple worker threads process tasks from a shared queue. Use 'poison pills' (None values) to gracefully shut down the workers.

Requirements:
- Producer adds tasks to queue
- Multiple workers consume tasks
- Graceful shutdown with poison pills
- Track completed tasks""",
            starter_code='''import queue
import threading
from typing import List, Callable

class TaskProcessor:
    """
    Producer-consumer task processor with worker pool.

    Usage:
        processor = TaskProcessor(num_workers=4)
        processor.start()

        for task in tasks:
            processor.submit(task)

        results = processor.shutdown()
    """

    def __init__(self, num_workers: int = 4):
        # Your implementation here
        pass

    def start(self):
        """Start the worker threads."""
        # Your implementation here
        pass

    def submit(self, task: Callable):
        """Submit a task (callable) for processing."""
        # Your implementation here
        pass

    def shutdown(self) -> List:
        """Shutdown workers and return all results."""
        # Your implementation here
        pass''',
            test_cases='''import time

# Test 1: Basic task processing
processor = TaskProcessor(num_workers=2)
processor.start()

def square(x):
    return x * x

for i in range(5):
    processor.submit(lambda i=i: square(i))

results = processor.shutdown()
assert sorted(results) == [0, 1, 4, 9, 16]

# Test 2: Tasks execute concurrently
processor = TaskProcessor(num_workers=4)
processor.start()

def slow_task(n):
    time.sleep(0.1)
    return n

start = time.time()
for i in range(4):
    processor.submit(lambda i=i: slow_task(i))

results = processor.shutdown()
elapsed = time.time() - start

# Should take ~0.1s (parallel), not ~0.4s (sequential)
assert elapsed < 0.3, f"Tasks should run in parallel, took {elapsed}s"
assert sorted(results) == [0, 1, 2, 3]

# Test 3: Handles exceptions gracefully
processor = TaskProcessor(num_workers=2)
processor.start()

def failing_task():
    raise ValueError("Task failed")

processor.submit(failing_task)
processor.submit(lambda: 42)

results = processor.shutdown()
# Should have at least the successful result
assert 42 in results

print("All tests passed!")''',
            solution='''import queue
import threading
from typing import List, Callable

class TaskProcessor:
    """Producer-consumer task processor with worker pool."""

    def __init__(self, num_workers: int = 4):
        self.num_workers = num_workers
        self.task_queue = queue.Queue()
        self.results = []
        self.results_lock = threading.Lock()
        self.workers = []

    def _worker(self):
        """Worker thread function."""
        while True:
            task = self.task_queue.get()

            if task is None:  # Poison pill
                self.task_queue.task_done()
                break

            try:
                result = task()
                with self.results_lock:
                    self.results.append(result)
            except Exception as e:
                pass  # Optionally log error
            finally:
                self.task_queue.task_done()

    def start(self):
        """Start the worker threads."""
        for _ in range(self.num_workers):
            t = threading.Thread(target=self._worker)
            t.start()
            self.workers.append(t)

    def submit(self, task: Callable):
        """Submit a task (callable) for processing."""
        self.task_queue.put(task)

    def shutdown(self) -> List:
        """Shutdown workers and return all results."""
        # Send poison pills
        for _ in range(self.num_workers):
            self.task_queue.put(None)

        # Wait for all tasks to complete
        self.task_queue.join()

        # Wait for all workers to finish
        for t in self.workers:
            t.join()

        return self.results''',
            explanation="""Producer-consumer pattern components:
1. **Queue**: Thread-safe communication between producer and workers
2. **Poison pills**: None values signal workers to stop
3. **task_done()/join()**: Synchronization for completion
4. **Results lock**: Protect shared results list

This pattern is the foundation of concurrent.futures.ThreadPoolExecutor.""",
            follow_up_questions=json.dumps([
                "How would you add timeout for stuck tasks?",
                "How does concurrent.futures simplify this?",
                "When would you use processes instead of threads?"
            ])
        ),

        CodingProblem(
            topic="Testing",
            difficulty=2,
            time_estimate=25,
            title="Database Testing with Fixtures",
            description="""Using pytest, create a fixture that sets up a temporary SQLite database, populates it with test data, and ensures it is cleaned up after the test.

Requirements:
- Create fixture that yields database connection
- Set up test table with sample data
- Clean up (close connection) after test
- Tests should be isolated""",
            starter_code='''import pytest
import sqlite3

# Write your fixtures and tests here

@pytest.fixture
def db_connection():
    """
    Fixture that provides a fresh SQLite database connection.
    Creates test table and cleans up after test.
    """
    # Your implementation here
    pass


def test_user_count(db_connection):
    """Test that we can count users."""
    # Your implementation here
    pass


def test_user_insert(db_connection):
    """Test that we can insert and retrieve a user."""
    # Your implementation here
    pass''',
            test_cases='''# These tests will be run by pytest
# The fixture should create a "users" table with columns: id, name, email

def test_user_count(db_connection):
    cursor = db_connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    assert count >= 0

def test_user_insert(db_connection):
    cursor = db_connection.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)",
                   ("Test User", "test@example.com"))
    db_connection.commit()

    cursor.execute("SELECT name FROM users WHERE email = ?", ("test@example.com",))
    row = cursor.fetchone()
    assert row[0] == "Test User"

def test_isolation(db_connection):
    # This test should start with a fresh database
    cursor = db_connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM users WHERE email = ?", ("test@example.com",))
    count = cursor.fetchone()[0]
    # The user from the previous test should NOT exist
    assert count == 0''',
            solution='''import pytest
import sqlite3

@pytest.fixture
def db_connection():
    """
    Fixture that provides a fresh SQLite database connection.
    Uses in-memory database for speed and isolation.
    """
    # Create in-memory database (fresh for each test)
    conn = sqlite3.connect(":memory:")

    # Set up schema
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)
    conn.commit()

    # Yield connection to test
    yield conn

    # Cleanup
    conn.close()


def test_user_count(db_connection):
    """Test that we can count users."""
    cursor = db_connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    assert count == 0  # Fresh database

def test_user_insert(db_connection):
    """Test that we can insert and retrieve a user."""
    cursor = db_connection.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)",
                   ("Alice", "alice@example.com"))
    db_connection.commit()

    cursor.execute("SELECT name FROM users WHERE email = ?", ("alice@example.com",))
    assert cursor.fetchone()[0] == "Alice"''',
            explanation="""Pytest fixtures for database testing:
1. **In-memory database**: Fast and isolated per test
2. **yield**: Code after yield runs as teardown
3. **Fresh state**: Each test gets a new database
4. **Parameterization**: Can be scoped (function, module, session)

This ensures tests are independent and reproducible.""",
            follow_up_questions=json.dumps([
                "How would you change the scope to share database across tests?",
                "How would you add transaction rollback for faster cleanup?",
                "How would you mock a database instead of using a real one?"
            ])
        ),

        CodingProblem(
            topic="API Design",
            difficulty=2,
            time_estimate=20,
            title="API Response Caching Layer",
            description="""Implement a caching layer for an API client. If the same URL is requested within the TTL period, return the cached response instead of making a network call.

Requirements:
- Cache responses by URL
- Respect TTL (time-to-live) for cache entries
- Thread-safe cache access
- Support cache invalidation""",
            starter_code='''import time
import threading
from typing import Optional, Any

class CachedAPIClient:
    """
    API client with response caching.

    Usage:
        client = CachedAPIClient(ttl=60)
        data = client.get("https://api.example.com/users")
        # Second call within 60s returns cached data
        data = client.get("https://api.example.com/users")
    """

    def __init__(self, ttl: int = 60):
        # Your implementation here
        pass

    def get(self, url: str) -> Any:
        """
        Fetch data from URL, using cache if available and valid.
        Returns parsed JSON response.
        """
        # Your implementation here
        pass

    def invalidate(self, url: str) -> None:
        """Remove URL from cache."""
        # Your implementation here
        pass

    def clear_cache(self) -> None:
        """Clear entire cache."""
        # Your implementation here
        pass''',
            test_cases='''import time

# Mock the actual HTTP call for testing
class MockCachedAPIClient(CachedAPIClient):
    def __init__(self, ttl=60):
        super().__init__(ttl)
        self.call_count = 0

    def _fetch(self, url):
        self.call_count += 1
        return {"url": url, "call": self.call_count}

# Test 1: Caches responses
client = MockCachedAPIClient(ttl=10)
result1 = client.get("http://example.com/api")
result2 = client.get("http://example.com/api")
assert result1 == result2
assert client.call_count == 1  # Only one actual fetch

# Test 2: Different URLs are cached separately
client = MockCachedAPIClient(ttl=10)
client.get("http://example.com/a")
client.get("http://example.com/b")
assert client.call_count == 2

# Test 3: Cache expires after TTL
client = MockCachedAPIClient(ttl=0.1)
client.get("http://example.com/api")
time.sleep(0.15)
client.get("http://example.com/api")
assert client.call_count == 2  # Fetched again after expiry

# Test 4: Manual invalidation
client = MockCachedAPIClient(ttl=10)
client.get("http://example.com/api")
client.invalidate("http://example.com/api")
client.get("http://example.com/api")
assert client.call_count == 2

# Test 5: Clear all cache
client = MockCachedAPIClient(ttl=10)
client.get("http://example.com/a")
client.get("http://example.com/b")
client.clear_cache()
client.get("http://example.com/a")
assert client.call_count == 3

print("All tests passed!")''',
            solution='''import time
import threading
from typing import Optional, Any

class CachedAPIClient:
    """API client with response caching."""

    def __init__(self, ttl: int = 60):
        self.ttl = ttl
        self._cache = {}  # url -> (data, expiry_time)
        self._lock = threading.Lock()

    def _fetch(self, url: str) -> Any:
        """Override this in subclass or mock for testing."""
        import requests
        response = requests.get(url)
        response.raise_for_status()
        return response.json()

    def get(self, url: str) -> Any:
        """Fetch data from URL, using cache if available and valid."""
        now = time.time()

        with self._lock:
            if url in self._cache:
                data, expiry = self._cache[url]
                if now < expiry:
                    return data

        # Cache miss or expired - fetch fresh data
        data = self._fetch(url)

        with self._lock:
            self._cache[url] = (data, now + self.ttl)

        return data

    def invalidate(self, url: str) -> None:
        """Remove URL from cache."""
        with self._lock:
            self._cache.pop(url, None)

    def clear_cache(self) -> None:
        """Clear entire cache."""
        with self._lock:
            self._cache.clear()''',
            explanation="""API caching considerations:
1. **TTL-based expiration**: Simple time-based invalidation
2. **Thread safety**: Lock for cache access
3. **Lazy expiration**: Check on access, not proactively
4. **Manual invalidation**: For when you know data changed

Production systems often use Redis or Memcached for distributed caching.""",
            follow_up_questions=json.dumps([
                "How would you add cache-control header support?",
                "How would you implement LRU eviction for cache size limits?",
                "What about caching POST requests (with request body as key)?"
            ])
        ),

        CodingProblem(
            topic="API Design",
            difficulty=2,
            time_estimate=25,
            title="REST Client with Built-in Retry",
            description="""Design a REST API client that wraps the requests library. Every request made by the client should automatically use a retry strategy with exponential backoff for 5xx status codes.

Requirements:
- Automatic retry for server errors (5xx)
- Exponential backoff between retries
- Configurable max retries
- Support GET, POST, PUT, DELETE methods""",
            starter_code='''import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

class ResilientClient:
    """
    HTTP client with automatic retry for transient failures.

    Usage:
        client = ResilientClient(max_retries=3)
        response = client.get("https://api.example.com/users")
        response = client.post("https://api.example.com/users", json={"name": "Alice"})
    """

    def __init__(self, max_retries: int = 3, backoff_factor: float = 0.5):
        # Your implementation here
        pass

    def get(self, url: str, **kwargs):
        # Your implementation here
        pass

    def post(self, url: str, **kwargs):
        # Your implementation here
        pass

    def put(self, url: str, **kwargs):
        # Your implementation here
        pass

    def delete(self, url: str, **kwargs):
        # Your implementation here
        pass''',
            test_cases='''# These tests verify the structure - actual retry behavior requires mocking

# Test 1: Client creates session with retry adapter
client = ResilientClient(max_retries=3, backoff_factor=0.5)
assert hasattr(client, 'session')

# Test 2: Methods exist and are callable
assert callable(client.get)
assert callable(client.post)
assert callable(client.put)
assert callable(client.delete)

# Test 3: Session has retry adapter mounted
adapters = list(client.session.adapters.keys())
assert "https://" in adapters or "http://" in adapters

print("All tests passed!")''',
            solution='''import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

class ResilientClient:
    """HTTP client with automatic retry for transient failures."""

    def __init__(self, max_retries: int = 3, backoff_factor: float = 0.5):
        self.session = requests.Session()

        # Configure retry strategy
        retry_strategy = Retry(
            total=max_retries,
            backoff_factor=backoff_factor,
            status_forcelist=[500, 502, 503, 504],
            allowed_methods=["GET", "POST", "PUT", "DELETE"],
            raise_on_status=False
        )

        # Mount adapter for both http and https
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    def get(self, url: str, **kwargs):
        response = self.session.get(url, **kwargs)
        response.raise_for_status()
        return response

    def post(self, url: str, **kwargs):
        response = self.session.post(url, **kwargs)
        response.raise_for_status()
        return response

    def put(self, url: str, **kwargs):
        response = self.session.put(url, **kwargs)
        response.raise_for_status()
        return response

    def delete(self, url: str, **kwargs):
        response = self.session.delete(url, **kwargs)
        response.raise_for_status()
        return response''',
            explanation="""Using urllib3's built-in retry:
1. **Retry class**: Handles backoff, status codes, and method filtering
2. **HTTPAdapter**: Bridges retry strategy to requests session
3. **status_forcelist**: Which HTTP codes trigger retry
4. **backoff_factor**: Exponential delay between retries

This leverages battle-tested retry logic instead of reinventing it.""",
            follow_up_questions=json.dumps([
                "When should you NOT retry (e.g., 400 errors)?",
                "How would you add request/response logging?",
                "How would you handle rate limiting (429) differently?"
            ])
        ),

        CodingProblem(
            topic="API Design",
            difficulty=2,
            time_estimate=25,
            title="Rate Limiter Class",
            description="""Implement a rate limiter using the token bucket algorithm.

Requirements:
- Initialize with rate (tokens per second) and capacity (max tokens)
- `acquire(tokens=1)` method that returns True if tokens available, False otherwise
- `wait_and_acquire(tokens=1)` that blocks until tokens are available
- Tokens refill continuously based on elapsed time
- Thread-safety not required for basic implementation""",
            starter_code='''import time

class RateLimiter:
    """
    Token bucket rate limiter.

    Usage:
        limiter = RateLimiter(rate=10, capacity=10)  # 10 requests/sec, burst of 10

        if limiter.acquire():
            # Make API call
            pass
        else:
            # Rate limited, try later
            pass

        # Or wait until allowed:
        limiter.wait_and_acquire()
        # Make API call (guaranteed to proceed)
    """

    def __init__(self, rate, capacity):
        """
        Initialize rate limiter.

        Args:
            rate: Tokens added per second
            capacity: Maximum tokens (burst size)
        """
        # Your implementation here
        pass

    def _refill(self):
        """Refill tokens based on elapsed time."""
        # Your implementation here
        pass

    def acquire(self, tokens=1):
        """
        Try to acquire tokens. Returns True if successful, False if rate limited.
        """
        # Your implementation here
        pass

    def wait_and_acquire(self, tokens=1):
        """
        Wait until tokens are available, then acquire them.
        """
        # Your implementation here
        pass


# Test your implementation:
# limiter = RateLimiter(rate=5, capacity=5)
# for i in range(10):
#     if limiter.acquire():
#         print(f"Request {i} allowed")
#     else:
#         print(f"Request {i} rate limited")''',
            test_cases='''# Test 1: Initial burst allowed
limiter = RateLimiter(rate=10, capacity=5)
for i in range(5):
    assert limiter.acquire(), f"Request {i} should be allowed"

# Test 2: Exceeding capacity is limited
limiter = RateLimiter(rate=10, capacity=3)
assert limiter.acquire()
assert limiter.acquire()
assert limiter.acquire()
assert not limiter.acquire(), "Should be rate limited"

# Test 3: Tokens refill over time
limiter = RateLimiter(rate=10, capacity=5)
for _ in range(5):
    limiter.acquire()
assert not limiter.acquire()
time.sleep(0.2)  # Should refill ~2 tokens
assert limiter.acquire(), "Should have refilled"

# Test 4: Can acquire multiple tokens
limiter = RateLimiter(rate=10, capacity=5)
assert limiter.acquire(3)
assert limiter.acquire(2)
assert not limiter.acquire(1), "No tokens left"

# Test 5: wait_and_acquire eventually succeeds
limiter = RateLimiter(rate=100, capacity=1)
limiter.acquire()  # Use the only token
start = time.time()
limiter.wait_and_acquire()  # Should wait for refill
elapsed = time.time() - start
assert elapsed < 0.1, "Should wait for refill"

# Test 6: Capacity limits max tokens
limiter = RateLimiter(rate=100, capacity=3)
time.sleep(0.1)  # Would add 10 tokens, but capped at capacity
assert limiter.acquire(3)
assert not limiter.acquire(1)

print("All tests passed!")''',
            solution='''import time

class RateLimiter:
    """Token bucket rate limiter."""

    def __init__(self, rate, capacity):
        self.rate = rate
        self.capacity = capacity
        self.tokens = capacity
        self.last_refill = time.time()

    def _refill(self):
        """Refill tokens based on elapsed time."""
        now = time.time()
        elapsed = now - self.last_refill
        self.tokens = min(self.capacity, self.tokens + elapsed * self.rate)
        self.last_refill = now

    def acquire(self, tokens=1):
        """Try to acquire tokens. Returns True if successful."""
        self._refill()
        if self.tokens >= tokens:
            self.tokens -= tokens
            return True
        return False

    def wait_and_acquire(self, tokens=1):
        """Wait until tokens are available, then acquire them."""
        while not self.acquire(tokens):
            # Calculate wait time needed
            needed = tokens - self.tokens
            wait_time = needed / self.rate
            time.sleep(max(0.001, wait_time))''',
            explanation="""Token Bucket Algorithm:
1. **Bucket starts full**: capacity tokens available
2. **Tokens consumed on request**: Remove tokens when granting access
3. **Continuous refill**: Add tokens based on time elapsed
4. **Capacity cap**: Never exceed maximum tokens

Used by: AWS, Google Cloud, Stripe, and most API providers

Alternatives:
- **Leaky bucket**: Fixed output rate
- **Sliding window**: Count requests in time window
- **Fixed window**: Simple but has edge case issues""",
            follow_up_questions=json.dumps([
                "How would you make this thread-safe?",
                "How would you implement sliding window instead?",
                "How would you add support for different rate limits per user?",
                "How would you persist rate limit state across restarts?"
            ])
        ),
    ]

    for problem in coding_problems:
        db.add(problem)

    db.commit()
    print(f"Seeded {len(topics)} topics, {len(questions)} questions, and {len(coding_problems)} coding problems.")
    db.close()


if __name__ == "__main__":
    seed_database()
