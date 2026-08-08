# -*- coding: utf-8 -*-
"""
Interview question bank.
Each question: role, difficulty, question, ideal_answer, keywords (comma separated), company (optional/general)
"""

QUESTIONS = []


def add(role, difficulty, question, ideal_answer, keywords, company="General"):
    QUESTIONS.append({
        "role": role,
        "difficulty": difficulty,
        "question": question,
        "ideal_answer": ideal_answer,
        "keywords": keywords,
        "company": company,
    })


# =========================================================
# SOFTWARE ENGINEER
# =========================================================
add("Software Engineer", "Easy", "What is the difference between a compiler and an interpreter?",
    "A compiler translates the entire source code into machine code before execution, producing an "
    "executable file, while an interpreter translates and executes code line by line at runtime "
    "without producing a separate executable. Compiled programs generally run faster, while "
    "interpreted programs are easier to debug and more portable.",
    "compiler,interpreter,machine code,source code,runtime,execution,translate")

add("Software Engineer", "Easy", "Explain the concept of Object-Oriented Programming and its four pillars.",
    "Object-Oriented Programming is a paradigm based on objects that contain data and behavior. "
    "Its four pillars are encapsulation, which hides internal state; abstraction, which exposes only "
    "essential features; inheritance, which allows a class to reuse properties of another class; and "
    "polymorphism, which allows objects to take multiple forms through method overriding and overloading.",
    "encapsulation,abstraction,inheritance,polymorphism,class,object,OOP")

add("Software Engineer", "Easy", "What is the difference between an array and a linked list?",
    "An array stores elements in contiguous memory locations with fixed size and constant time random "
    "access, while a linked list stores elements as nodes connected by pointers, allowing dynamic size "
    "and efficient insertion or deletion but only sequential access.",
    "array,linked list,contiguous memory,pointer,node,dynamic size,random access")

add("Software Engineer", "Easy", "What is version control and why is Git widely used?",
    "Version control is a system that records changes to files over time so specific versions can be "
    "recalled later. Git is widely used because it is distributed, fast, supports branching and merging "
    "efficiently, and allows multiple developers to collaborate without overwriting each other's work.",
    "version control,git,branching,merging,repository,commit,distributed")

add("Software Engineer", "Easy", "Explain what an API is and how it is used in software development.",
    "An API, or Application Programming Interface, is a set of rules and protocols that allows different "
    "software applications to communicate with each other. It defines the methods and data formats "
    "applications can use to request and exchange information, enabling integration between systems.",
    "API,interface,request,response,endpoint,integration,protocol")

add("Software Engineer", "Easy", "What is the difference between stack and heap memory?",
    "Stack memory is used for static memory allocation such as local variables and function calls, "
    "follows a last-in-first-out order, and is automatically managed. Heap memory is used for dynamic "
    "memory allocation, is managed manually or by garbage collection, and persists until explicitly freed.",
    "stack,heap,memory allocation,LIFO,garbage collection,dynamic allocation")

add("Software Engineer", "Easy", "What is exception handling and why is it important?",
    "Exception handling is a mechanism that catches and manages runtime errors using constructs like "
    "try, catch, and finally so that a program can respond gracefully to unexpected situations instead "
    "of crashing, improving reliability and user experience.",
    "exception,try catch,error handling,runtime error,finally,reliability")

add("Software Engineer", "Medium", "Explain the SOLID principles of software design.",
    "SOLID stands for Single Responsibility, Open-Closed, Liskov Substitution, Interface Segregation, "
    "and Dependency Inversion principles. Together they guide developers to write maintainable, "
    "extensible, and loosely coupled object-oriented code by ensuring each class has one responsibility, "
    "modules are open for extension but closed for modification, subclasses are substitutable for their "
    "base classes, interfaces are specific, and high-level modules depend on abstractions.",
    "SOLID,single responsibility,open closed,liskov substitution,interface segregation,dependency inversion")

add("Software Engineer", "Medium", "What is the difference between process and thread?",
    "A process is an independent program in execution with its own memory space, while a thread is a "
    "lightweight unit of execution within a process that shares memory with other threads of the same "
    "process. Threads are cheaper to create and allow concurrent execution within a single process.",
    "process,thread,memory space,concurrency,lightweight,execution,parallelism")

add("Software Engineer", "Medium", "Explain the concept of Big O notation with examples.",
    "Big O notation describes the upper bound of an algorithm's time or space complexity as input size "
    "grows, helping compare algorithm efficiency. For example, accessing an array element is O(1), a "
    "linear search is O(n), and a nested loop over the same array is O(n squared).",
    "Big O,time complexity,space complexity,algorithm,efficiency,O(n),O(log n)")

add("Software Engineer", "Medium", "What are design patterns? Explain the Singleton pattern.",
    "Design patterns are proven, reusable solutions to common software design problems. The Singleton "
    "pattern ensures a class has only one instance and provides a global point of access to it, which is "
    "useful for shared resources like configuration managers or connection pools.",
    "design pattern,singleton,instance,reusable,global access,creational pattern")

add("Software Engineer", "Medium", "What is the difference between synchronous and asynchronous programming?",
    "Synchronous programming executes tasks sequentially, blocking further execution until the current "
    "task completes, while asynchronous programming allows tasks to run independently, letting the "
    "program continue executing other code while waiting for a long-running operation like an API call "
    "to finish.",
    "synchronous,asynchronous,blocking,non-blocking,callback,concurrency,event loop")

add("Software Engineer", "Medium", "Explain normalization in databases and its purpose.",
    "Normalization is the process of organizing database tables to reduce data redundancy and improve "
    "data integrity by dividing large tables into smaller related tables and defining relationships "
    "between them, typically following normal forms such as 1NF, 2NF, and 3NF.",
    "normalization,redundancy,data integrity,1NF,2NF,3NF,database design")

add("Software Engineer", "Medium", "What is the difference between REST and SOAP APIs?",
    "REST is an architectural style that uses standard HTTP methods and is lightweight, stateless, and "
    "typically uses JSON, while SOAP is a strict protocol that uses XML messaging, requires a formal "
    "contract, and supports built-in error handling and security standards, making it heavier but more "
    "rigorous.",
    "REST,SOAP,HTTP,XML,JSON,stateless,protocol,web service")

add("Software Engineer", "Hard", "Explain how a hash table works and how collisions are handled.",
    "A hash table stores key-value pairs by computing a hash of the key to determine an index in an "
    "underlying array, allowing average constant time lookup, insertion, and deletion. Collisions, "
    "where two keys hash to the same index, are handled using techniques like chaining, where each "
    "bucket stores a linked list of entries, or open addressing, where the table probes for the next "
    "available slot.",
    "hash table,hashing,collision,chaining,open addressing,bucket,key value")

add("Software Engineer", "Hard", "What is CAP theorem and how does it apply to distributed systems?",
    "The CAP theorem states that a distributed data store can only guarantee two of three properties "
    "simultaneously: Consistency, meaning every read receives the latest write; Availability, meaning "
    "every request receives a response; and Partition tolerance, meaning the system continues to operate "
    "despite network partitions. Since network partitions are unavoidable in practice, distributed "
    "systems must trade off between consistency and availability.",
    "CAP theorem,consistency,availability,partition tolerance,distributed system,tradeoff")

add("Software Engineer", "Hard", "Explain the concept of microservices architecture and its trade-offs.",
    "Microservices architecture structures an application as a collection of small, independently "
    "deployable services, each responsible for a specific business capability and communicating over "
    "lightweight protocols like HTTP or messaging queues. It improves scalability, fault isolation, and "
    "independent deployment, but introduces trade-offs such as increased operational complexity, network "
    "latency, and the need for robust service discovery and monitoring.",
    "microservices,scalability,fault isolation,deployment,latency,service discovery,architecture")

add("Software Engineer", "Hard", "How would you design a URL shortening service like bit.ly?",
    "A URL shortening service would generate a unique short code for each long URL, typically using a "
    "base62 encoding of an auto-incrementing ID or a hash function with collision checks, store the "
    "mapping in a fast key-value database, and use a redirect service that looks up the original URL on "
    "each request. Considerations include caching frequently accessed URLs, handling high read "
    "throughput, expiring old links, and ensuring the system scales horizontally.",
    "URL shortening,base62,hashing,key value store,caching,scalability,redirect,system design")

add("Software Engineer", "Hard", "What are ACID properties in database transactions?",
    "ACID stands for Atomicity, Consistency, Isolation, and Durability. Atomicity ensures a transaction "
    "either fully completes or has no effect at all, Consistency ensures the database moves from one "
    "valid state to another, Isolation ensures concurrent transactions do not interfere with each other, "
    "and Durability ensures committed changes survive system failures.",
    "ACID,atomicity,consistency,isolation,durability,transaction,database")


# =========================================================
# JAVA DEVELOPER
# =========================================================
add("Java Developer", "Easy", "What is the difference between JDK, JRE, and JVM?",
    "JDK, the Java Development Kit, includes tools to develop Java applications including a compiler. "
    "JRE, the Java Runtime Environment, provides libraries and the JVM needed to run Java applications. "
    "JVM, the Java Virtual Machine, executes Java bytecode and provides platform independence.",
    "JDK,JRE,JVM,bytecode,compiler,platform independence")

add("Java Developer", "Easy", "What is the difference between == and .equals() in Java?",
    "The == operator compares references, checking whether two variables point to the same object in "
    "memory, while the .equals() method compares the actual content or value of objects, and can be "
    "overridden to define custom equality logic, as String and wrapper classes do.",
    "equals,reference,object comparison,==,value comparison,override")

add("Java Developer", "Easy", "What are the main features of Java?",
    "Java is platform independent through bytecode and the JVM, object-oriented, secure through the "
    "sandboxed runtime, robust with strong memory management and exception handling, multithreaded, and "
    "supports automatic garbage collection.",
    "platform independent,object oriented,JVM,garbage collection,multithreading,robust,secure")

add("Java Developer", "Easy", "What is a constructor in Java?",
    "A constructor is a special method used to initialize objects when they are created. It has the same "
    "name as the class, has no return type, and can be overloaded to provide different ways to "
    "initialize an object.",
    "constructor,initialization,class,overloading,object creation")

add("Java Developer", "Easy", "Explain the difference between an abstract class and an interface in Java.",
    "An abstract class can have both abstract and concrete methods along with state, and a class can "
    "extend only one abstract class, while an interface traditionally defines only method signatures "
    "(with default and static methods allowed since Java 8) and a class can implement multiple "
    "interfaces, supporting multiple inheritance of type.",
    "abstract class,interface,multiple inheritance,method signature,default method")

add("Java Developer", "Easy", "What is the purpose of the 'final' keyword in Java?",
    "The final keyword can be applied to a variable to make it a constant, to a method to prevent it "
    "from being overridden, and to a class to prevent it from being subclassed, providing immutability "
    "and design restrictions where needed.",
    "final,constant,immutability,override,subclass")

add("Java Developer", "Easy", "What is exception handling in Java and what are checked and unchecked exceptions?",
    "Exception handling in Java uses try, catch, finally, and throw to manage runtime errors. Checked "
    "exceptions, like IOException, are checked at compile time and must be declared or caught, while "
    "unchecked exceptions, like NullPointerException, occur at runtime and extend RuntimeException.",
    "checked exception,unchecked exception,try catch,RuntimeException,IOException")

add("Java Developer", "Medium", "Explain the concept of garbage collection in Java.",
    "Garbage collection in Java automatically reclaims memory occupied by objects that are no longer "
    "reachable from any live thread, freeing developers from manual memory management. The JVM uses "
    "generational collection, dividing the heap into young and old generations, and algorithms like "
    "mark-and-sweep to identify and remove unreachable objects.",
    "garbage collection,heap,generational,mark and sweep,memory management,reachability")

add("Java Developer", "Medium", "What is the difference between ArrayList and LinkedList in Java?",
    "ArrayList is backed by a dynamic array offering fast constant time random access but slower "
    "insertion and deletion in the middle since elements must shift, while LinkedList is backed by a "
    "doubly linked list offering fast insertion and deletion but slower sequential access since it must "
    "traverse nodes.",
    "ArrayList,LinkedList,dynamic array,doubly linked list,random access,insertion,deletion")

add("Java Developer", "Medium", "Explain multithreading and how you create a thread in Java.",
    "Multithreading allows multiple threads to execute concurrently within a program to improve "
    "performance and responsiveness. In Java, a thread can be created by extending the Thread class and "
    "overriding its run method, or by implementing the Runnable interface and passing it to a Thread "
    "object, then calling start().",
    "multithreading,Thread class,Runnable,start,run method,concurrency")

add("Java Developer", "Medium", "What is the Java Collections Framework?",
    "The Java Collections Framework is a unified architecture for storing and manipulating groups of "
    "objects, including interfaces like List, Set, and Map, and their implementations like ArrayList, "
    "HashSet, and HashMap, along with algorithms for sorting and searching.",
    "Collections Framework,List,Set,Map,HashMap,ArrayList,algorithm")

add("Java Developer", "Medium", "What is the difference between HashMap and Hashtable?",
    "HashMap is not synchronized, allows one null key and multiple null values, and is generally faster, "
    "while Hashtable is synchronized, thread-safe, and does not allow null keys or values, making it "
    "suitable for legacy multi-threaded applications though ConcurrentHashMap is now preferred.",
    "HashMap,Hashtable,synchronized,thread safe,null key,ConcurrentHashMap")

add("Java Developer", "Medium", "Explain method overloading versus method overriding in Java.",
    "Method overloading occurs when multiple methods share the same name but differ in parameter list "
    "within the same class, resolved at compile time, while method overriding occurs when a subclass "
    "provides a specific implementation of a method already defined in its superclass, resolved at "
    "runtime through dynamic dispatch.",
    "overloading,overriding,compile time,runtime,dynamic dispatch,polymorphism")

add("Java Developer", "Hard", "Explain the Java memory model and how it relates to concurrency.",
    "The Java Memory Model defines how threads interact through memory and what behaviors are allowed in "
    "concurrent execution, specifying rules for visibility and ordering of variable reads and writes "
    "across threads. It guarantees that changes made by one thread become visible to others through "
    "constructs like synchronized blocks, volatile variables, and happens-before relationships, which "
    "prevent issues like reordering and stale reads.",
    "Java Memory Model,visibility,volatile,synchronized,happens-before,concurrency")

add("Java Developer", "Hard", "What are Java streams and how do they differ from collections?",
    "Java Streams, introduced in Java 8, represent a sequence of elements that support functional-style "
    "operations like map, filter, and reduce, and are lazily evaluated and can be processed in parallel. "
    "Unlike collections, which are in-memory data structures that store elements, streams do not store "
    "data; they compute elements on demand and are typically consumed only once.",
    "stream,collection,map,filter,reduce,lazy evaluation,parallel stream")

add("Java Developer", "Hard", "Explain how the JVM class loading mechanism works.",
    "The JVM loads classes through a hierarchical class loader system consisting of the bootstrap, "
    "extension, and application class loaders, following a delegation model where each loader first asks "
    "its parent to load a class before attempting to load it itself. Class loading involves three phases: "
    "loading the bytecode, linking which includes verification, preparation, and resolution, and "
    "initialization which executes static initializers.",
    "class loader,bootstrap,delegation model,linking,verification,initialization,bytecode")

add("Java Developer", "Hard", "What is the difference between deep copy and shallow copy, and how do you implement them in Java?",
    "A shallow copy duplicates an object but copies references to nested objects, so changes to nested "
    "objects affect both copies, while a deep copy recursively duplicates all nested objects so the "
    "copies are fully independent. In Java, shallow copy can be done with Object.clone() by default, "
    "while deep copy requires manually cloning nested fields or using serialization.",
    "shallow copy,deep copy,clone,serialization,nested object,reference")


# =========================================================
# PYTHON DEVELOPER
# =========================================================
add("Python Developer", "Easy", "What are the key features of Python?",
    "Python is an interpreted, dynamically typed, high-level language known for its simple readable "
    "syntax, extensive standard library, support for multiple programming paradigms, and a large "
    "ecosystem of third-party packages, making it popular for web development, data science, and "
    "automation.",
    "interpreted,dynamically typed,readable syntax,standard library,high level")

add("Python Developer", "Easy", "What is the difference between a list and a tuple in Python?",
    "A list is mutable, meaning its elements can be changed after creation, and uses square brackets, "
    "while a tuple is immutable, cannot be modified after creation, and uses parentheses, making tuples "
    "slightly faster and suitable as dictionary keys.",
    "list,tuple,mutable,immutable,square brackets,parentheses")

add("Python Developer", "Easy", "What are Python's data types?",
    "Python supports built-in data types including integers, floats, strings, booleans, and complex "
    "numbers as scalar types, along with collection types like lists, tuples, sets, and dictionaries "
    "that can hold multiple values.",
    "int,float,string,boolean,list,tuple,dictionary,set,data type")

add("Python Developer", "Easy", "What is the difference between a shallow copy and a deep copy in Python?",
    "A shallow copy, made with copy.copy(), creates a new object but references the same nested objects, "
    "so changes to nested elements affect both, while a deep copy, made with copy.deepcopy(), "
    "recursively copies all nested objects so the two are completely independent.",
    "shallow copy,deep copy,copy module,nested object,mutable")

add("Python Developer", "Easy", "What are Python decorators?",
    "A decorator is a function that takes another function as an argument, adds some functionality, and "
    "returns a new function, allowing behavior like logging, timing, or access control to be added to "
    "existing functions without modifying their code, using the @decorator syntax.",
    "decorator,function,wrapper,@syntax,higher order function")

add("Python Developer", "Easy", "What is the difference between a module and a package in Python?",
    "A module is a single Python file containing functions, classes, and variables that can be imported, "
    "while a package is a directory containing multiple modules along with an __init__.py file, "
    "organizing related modules into a hierarchical namespace.",
    "module,package,__init__.py,import,namespace")

add("Python Developer", "Easy", "How does exception handling work in Python?",
    "Python uses try, except, else, and finally blocks to handle exceptions. Code that might raise an "
    "error is placed in the try block, the except block catches and handles specific exceptions, else "
    "runs if no exception occurred, and finally always executes for cleanup regardless of the outcome.",
    "try except,finally,else,exception handling,raise")

add("Python Developer", "Medium", "Explain the Global Interpreter Lock (GIL) in Python.",
    "The Global Interpreter Lock is a mutex in CPython that allows only one thread to execute Python "
    "bytecode at a time, even on multi-core systems. It simplifies memory management and avoids race "
    "conditions but limits true parallelism for CPU-bound multithreaded programs, which is why "
    "multiprocessing or async approaches are often used instead for CPU-heavy tasks.",
    "GIL,Global Interpreter Lock,CPython,thread,multiprocessing,parallelism,mutex")

add("Python Developer", "Medium", "What are list comprehensions and generator expressions? How do they differ?",
    "A list comprehension creates a full list in memory using a concise syntax like [x for x in range(10)], "
    "while a generator expression, using parentheses instead of brackets, produces values lazily one at "
    "a time and is more memory efficient for large or infinite sequences since it does not store the "
    "entire result at once.",
    "list comprehension,generator expression,lazy evaluation,memory efficient,yield")

add("Python Developer", "Medium", "What is the difference between *args and **kwargs?",
    "*args allows a function to accept a variable number of positional arguments, collected into a "
    "tuple, while **kwargs allows a function to accept a variable number of keyword arguments, collected "
    "into a dictionary, giving functions flexible signatures.",
    "*args,**kwargs,positional arguments,keyword arguments,tuple,dictionary,variable arguments")

add("Python Developer", "Medium", "Explain Python's memory management and garbage collection.",
    "Python manages memory through private heaps and uses reference counting as the primary mechanism, "
    "where an object is deallocated once its reference count drops to zero. It also has a cyclic garbage "
    "collector to detect and clean up reference cycles that reference counting alone cannot handle.",
    "memory management,reference counting,garbage collector,cyclic reference,heap")

add("Python Developer", "Medium", "What is the difference between a class method, static method, and instance method?",
    "An instance method takes self as its first parameter and can access and modify instance state, a "
    "class method takes cls as its first parameter and can access or modify class-level state using the "
    "@classmethod decorator, and a static method takes neither and behaves like a regular function "
    "grouped inside the class using the @staticmethod decorator.",
    "instance method,class method,static method,self,cls,@classmethod,@staticmethod")

add("Python Developer", "Medium", "What are Python virtual environments and why are they used?",
    "A virtual environment is an isolated Python environment with its own installed packages, separate "
    "from the system-wide Python installation, created using tools like venv or virtualenv. It allows "
    "different projects to use different, potentially conflicting package versions without interference.",
    "virtual environment,venv,virtualenv,dependency isolation,pip")

add("Python Developer", "Hard", "Explain how Python's asyncio and coroutines work.",
    "Asyncio provides an event loop that manages the execution of coroutines, which are functions defined "
    "with async def that can pause execution at await points without blocking the entire program. This "
    "cooperative multitasking model allows a single thread to efficiently handle many I/O-bound "
    "operations concurrently by switching between tasks whenever one is waiting on I/O.",
    "asyncio,coroutine,event loop,await,async def,concurrency,I/O bound")

add("Python Developer", "Hard", "What are metaclasses in Python?",
    "A metaclass is the class of a class, defining how classes themselves behave; by default, classes "
    "are instances of the built-in type metaclass. Custom metaclasses, created by subclassing type, allow "
    "developers to intercept and customize class creation, such as automatically registering subclasses "
    "or enforcing coding standards.",
    "metaclass,type,class creation,__new__,__init__,customization")

add("Python Developer", "Hard", "How does Python handle memory optimization for small integers and strings?",
    "CPython caches small integers, typically between -5 and 256, and certain short strings, a "
    "technique called interning, so that repeated references to the same small value point to the same "
    "object in memory rather than creating duplicates, reducing memory overhead and speeding up "
    "comparisons using identity checks.",
    "interning,caching,small integer,string interning,CPython,memory optimization")

add("Python Developer", "Hard", "Explain the difference between multiprocessing and multithreading in Python and when to use each.",
    "Multithreading runs multiple threads within a single process sharing memory, but is limited by the "
    "GIL for CPU-bound tasks, making it best suited for I/O-bound work like network requests. "
    "Multiprocessing runs separate processes each with its own Python interpreter and memory space, "
    "bypassing the GIL, making it better suited for CPU-bound tasks like heavy computation, though it has "
    "higher memory overhead and inter-process communication cost.",
    "multiprocessing,multithreading,GIL,CPU bound,I/O bound,process,memory overhead")


# =========================================================
# AI/ML ENGINEER
# =========================================================
add("AI/ML Engineer", "Easy", "What is the difference between supervised and unsupervised learning?",
    "Supervised learning trains a model on labeled data where the correct output is known, learning to "
    "map inputs to outputs, as in classification and regression, while unsupervised learning works with "
    "unlabeled data to discover hidden patterns or structure, as in clustering and dimensionality "
    "reduction.",
    "supervised learning,unsupervised learning,labeled data,classification,regression,clustering")

add("AI/ML Engineer", "Easy", "What is overfitting and how can it be prevented?",
    "Overfitting occurs when a model learns the training data too closely, including its noise, and "
    "performs poorly on unseen data. It can be prevented using techniques like regularization, cross "
    "validation, gathering more training data, simplifying the model, or using dropout in neural "
    "networks.",
    "overfitting,regularization,cross validation,dropout,generalization,training data")

add("AI/ML Engineer", "Easy", "What is the difference between classification and regression?",
    "Classification predicts a discrete category or class label, such as spam or not spam, while "
    "regression predicts a continuous numerical value, such as house price, and they require different "
    "evaluation metrics and loss functions.",
    "classification,regression,discrete,continuous,label,prediction")

add("AI/ML Engineer", "Easy", "What is a neural network?",
    "A neural network is a computational model inspired by the human brain, consisting of layers of "
    "interconnected nodes or neurons that apply weighted sums and activation functions to transform "
    "input data into output predictions, learning by adjusting weights through backpropagation.",
    "neural network,neuron,layer,weight,activation function,backpropagation")

add("AI/ML Engineer", "Easy", "What is the purpose of a train-test split?",
    "A train-test split divides a dataset into a training set used to fit the model and a separate test "
    "set used to evaluate its performance on unseen data, helping estimate how well the model will "
    "generalize to new, real-world data.",
    "train test split,training set,test set,generalization,evaluation")

add("AI/ML Engineer", "Easy", "What are features and labels in a machine learning dataset?",
    "Features are the input variables or attributes used to make predictions, while labels are the "
    "target output values that the model is trained to predict, and in supervised learning both are "
    "provided during training so the model can learn the mapping between them.",
    "feature,label,input variable,target,supervised learning,dataset")

add("AI/ML Engineer", "Medium", "Explain the bias-variance tradeoff.",
    "Bias is the error from overly simplistic assumptions in a model, causing underfitting, while "
    "variance is the error from sensitivity to small fluctuations in training data, causing overfitting. "
    "The bias-variance tradeoff describes how reducing one often increases the other, and the goal is to "
    "find a model complexity that minimizes total error on unseen data.",
    "bias,variance,tradeoff,underfitting,overfitting,model complexity")

add("AI/ML Engineer", "Medium", "What is gradient descent and how does it work?",
    "Gradient descent is an optimization algorithm that iteratively adjusts model parameters in the "
    "direction opposite to the gradient of the loss function with respect to those parameters, gradually "
    "minimizing the loss. The learning rate controls the step size, and variants like stochastic and "
    "mini-batch gradient descent trade off speed and stability.",
    "gradient descent,loss function,learning rate,optimization,stochastic,mini-batch")

add("AI/ML Engineer", "Medium", "What is the difference between bagging and boosting?",
    "Bagging, used in algorithms like Random Forest, trains multiple models in parallel on random "
    "subsets of data and averages their predictions to reduce variance, while boosting, used in "
    "algorithms like AdaBoost and XGBoost, trains models sequentially where each new model focuses on "
    "correcting the errors of the previous ones, reducing bias.",
    "bagging,boosting,random forest,ensemble,variance,bias,AdaBoost")

add("AI/ML Engineer", "Medium", "Explain precision, recall, and F1-score.",
    "Precision measures the proportion of predicted positives that are actually correct, recall measures "
    "the proportion of actual positives that were correctly identified, and F1-score is the harmonic "
    "mean of precision and recall, providing a single metric that balances both, especially useful for "
    "imbalanced datasets.",
    "precision,recall,F1 score,true positive,false positive,imbalanced dataset")

add("AI/ML Engineer", "Medium", "What is regularization and what is the difference between L1 and L2 regularization?",
    "Regularization adds a penalty term to the loss function to discourage overly complex models and "
    "reduce overfitting. L1 regularization, or Lasso, adds the sum of absolute values of weights and can "
    "shrink some weights to exactly zero, performing feature selection, while L2 regularization, or "
    "Ridge, adds the sum of squared weights, shrinking weights smoothly without eliminating them.",
    "regularization,L1,L2,Lasso,Ridge,penalty,overfitting,feature selection")

add("AI/ML Engineer", "Medium", "What is transfer learning?",
    "Transfer learning is a technique where a model pretrained on a large dataset for one task is reused "
    "as a starting point for a related task, fine-tuning some or all of its layers on a smaller "
    "task-specific dataset, saving training time and improving performance when labeled data is limited.",
    "transfer learning,pretrained model,fine tuning,feature extraction,domain adaptation")

add("AI/ML Engineer", "Hard", "Explain how backpropagation works in a neural network.",
    "Backpropagation computes the gradient of the loss function with respect to each weight by applying "
    "the chain rule of calculus, propagating the error backward from the output layer to the input "
    "layer. These gradients are then used by an optimizer like gradient descent to update the weights in "
    "a direction that reduces the loss, enabling the network to learn from data.",
    "backpropagation,chain rule,gradient,loss function,weight update,neural network")

add("AI/ML Engineer", "Hard", "What is the vanishing gradient problem and how can it be addressed?",
    "The vanishing gradient problem occurs in deep neural networks when gradients become extremely small "
    "as they are propagated backward through many layers, causing earlier layers to learn very slowly or "
    "not at all. It can be addressed using activation functions like ReLU instead of sigmoid, batch "
    "normalization, residual connections, and careful weight initialization.",
    "vanishing gradient,ReLU,batch normalization,residual connection,weight initialization,deep network")

add("AI/ML Engineer", "Hard", "Explain the architecture and purpose of a transformer model.",
    "A transformer model relies on a self-attention mechanism that allows it to weigh the importance of "
    "different tokens in a sequence relative to each other, regardless of their distance, processing "
    "sequences in parallel rather than sequentially like RNNs. It consists of stacked encoder and "
    "decoder blocks with multi-head attention and feed-forward layers, and forms the basis of models "
    "like BERT and GPT.",
    "transformer,self attention,multi-head attention,encoder,decoder,BERT,GPT")

add("AI/ML Engineer", "Hard", "How would you handle an imbalanced dataset in a classification problem?",
    "Imbalanced datasets can be handled using resampling techniques such as oversampling the minority "
    "class with methods like SMOTE or undersampling the majority class, adjusting class weights in the "
    "loss function to penalize misclassifying the minority class more heavily, using evaluation metrics "
    "like F1-score or AUC-ROC instead of accuracy, and considering ensemble methods designed for "
    "imbalance.",
    "imbalanced dataset,SMOTE,oversampling,undersampling,class weight,AUC-ROC")


# =========================================================
# DATA ANALYST
# =========================================================
add("Data Analyst", "Easy", "What is the difference between structured and unstructured data?",
    "Structured data is organized in a predefined format such as rows and columns in a relational "
    "database, making it easy to search and analyze, while unstructured data, such as text, images, or "
    "videos, has no predefined format and requires additional processing to extract useful information.",
    "structured data,unstructured data,relational database,rows and columns,text data")

add("Data Analyst", "Easy", "What are the main steps in a typical data analysis process?",
    "A typical data analysis process includes defining the problem, collecting relevant data, cleaning "
    "and preprocessing the data to handle missing values and errors, performing exploratory data "
    "analysis, applying statistical or analytical techniques, and finally presenting insights through "
    "visualizations and reports.",
    "data collection,data cleaning,exploratory data analysis,visualization,insights,preprocessing")

add("Data Analyst", "Easy", "What is a pivot table and why is it useful?",
    "A pivot table is a data summarization tool that allows users to reorganize, group, and aggregate "
    "data from a larger dataset, making it easy to spot trends, compare categories, and calculate "
    "summary statistics like sums and averages without writing complex formulas.",
    "pivot table,aggregation,summarization,grouping,trends,summary statistics")

add("Data Analyst", "Easy", "What is the difference between a primary key and a foreign key in SQL?",
    "A primary key uniquely identifies each record in a table and cannot contain null values, while a "
    "foreign key is a column in one table that references the primary key in another table, establishing "
    "a relationship between the two tables.",
    "primary key,foreign key,SQL,unique identifier,relationship,table")

add("Data Analyst", "Easy", "What is data cleaning and why is it important?",
    "Data cleaning is the process of detecting and correcting inaccurate, incomplete, or duplicate data "
    "in a dataset. It is important because raw data often contains errors, missing values, or "
    "inconsistencies that can lead to misleading analysis and poor business decisions if not addressed.",
    "data cleaning,missing values,duplicate data,data quality,preprocessing")

add("Data Analyst", "Easy", "What are common data visualization chart types and when would you use them?",
    "Bar charts compare quantities across categories, line charts show trends over time, pie charts show "
    "proportions of a whole, scatter plots show relationships between two numeric variables, and "
    "histograms show the distribution of a single numeric variable.",
    "bar chart,line chart,pie chart,scatter plot,histogram,visualization")

add("Data Analyst", "Medium", "Explain the difference between INNER JOIN, LEFT JOIN, and RIGHT JOIN in SQL.",
    "An INNER JOIN returns only rows that have matching values in both tables, a LEFT JOIN returns all "
    "rows from the left table along with matched rows from the right table, filling unmatched columns "
    "with null, and a RIGHT JOIN returns all rows from the right table along with matched rows from the "
    "left table, filling unmatched columns with null.",
    "INNER JOIN,LEFT JOIN,RIGHT JOIN,SQL,matching rows,null")

add("Data Analyst", "Medium", "What is the difference between correlation and causation?",
    "Correlation indicates that two variables move together in a statistical relationship, but it does "
    "not imply that one variable causes the other to change. Causation means that a change in one "
    "variable directly produces a change in another, which typically requires controlled experiments or "
    "causal inference methods to establish rather than observational correlation alone.",
    "correlation,causation,statistical relationship,confounding variable,experiment")

add("Data Analyst", "Medium", "How do you handle missing data in a dataset?",
    "Missing data can be handled by removing rows or columns with excessive missing values, imputing "
    "missing values using the mean, median, mode, or a predictive model, or using algorithms that can "
    "natively handle missing values, depending on the amount and pattern of missingness and its impact "
    "on the analysis.",
    "missing data,imputation,mean,median,mode,deletion")

add("Data Analyst", "Medium", "What is the difference between GROUP BY and HAVING in SQL?",
    "GROUP BY groups rows sharing a common value in specified columns so aggregate functions like COUNT "
    "or SUM can be applied to each group, while HAVING filters those grouped results based on a "
    "condition applied to the aggregated values, similar to how WHERE filters individual rows before "
    "grouping.",
    "GROUP BY,HAVING,aggregate function,SQL,filtering,WHERE clause")

add("Data Analyst", "Medium", "What are key performance indicators (KPIs) and how do you choose them?",
    "KPIs are measurable values that indicate how effectively an organization or process is achieving key "
    "objectives. They should be chosen based on alignment with business goals, be specific and "
    "measurable, actionable, and relevant to the stakeholders who will use them to make decisions.",
    "KPI,key performance indicator,metric,business goal,measurable")

add("Data Analyst", "Medium", "Explain the concept of A/B testing.",
    "A/B testing is a controlled experiment where two versions, A and B, of a variable such as a webpage "
    "or feature are shown to different randomly assigned user groups to statistically determine which "
    "version performs better against a defined metric, helping make data-driven decisions.",
    "A/B testing,controlled experiment,statistical significance,metric,randomization")

add("Data Analyst", "Hard", "How would you detect and handle outliers in a dataset?",
    "Outliers can be detected using statistical methods like the interquartile range or z-scores, or "
    "visually using box plots and scatter plots. Once detected, they can be handled by investigating "
    "whether they represent genuine data or errors, removing them if they are errors, capping them using "
    "winsorization, or using models robust to outliers depending on the context of the analysis.",
    "outlier,interquartile range,z-score,box plot,winsorization,robust model")

add("Data Analyst", "Hard", "Explain window functions in SQL and provide an example use case.",
    "Window functions perform calculations across a set of rows related to the current row without "
    "collapsing the result into a single row, unlike aggregate functions with GROUP BY. For example, "
    "RANK() OVER (PARTITION BY department ORDER BY salary DESC) assigns a salary rank within each "
    "department while still returning every individual row.",
    "window function,PARTITION BY,RANK,OVER clause,SQL,ranking")

add("Data Analyst", "Hard", "What statistical significance testing would you use to compare two groups, and why?",
    "For comparing means of two independent groups with roughly normal data, a two-sample t-test is "
    "appropriate; for comparing proportions, a chi-square test or z-test for proportions is used; and for "
    "non-normal data, a non-parametric test like the Mann-Whitney U test is preferred. The choice depends "
    "on the data type, distribution, and sample size, and a p-value threshold determines statistical "
    "significance.",
    "t-test,chi-square,p-value,statistical significance,Mann-Whitney,hypothesis testing")

add("Data Analyst", "Hard", "How would you design a dashboard to track e-commerce sales performance?",
    "An effective dashboard would include high-level KPIs like total revenue, order volume, and "
    "conversion rate at the top, trend charts showing performance over time, breakdowns by product "
    "category, region, or channel, and drill-down capability for deeper investigation, while ensuring "
    "the visuals are refreshed regularly and tailored to the audience's decision-making needs.",
    "dashboard,KPI,revenue,conversion rate,drill down,visualization,e-commerce")


# =========================================================
# FRONTEND DEVELOPER
# =========================================================
add("Frontend Developer", "Easy", "What is the difference between HTML, CSS, and JavaScript?",
    "HTML provides the structure and content of a web page using elements and tags, CSS controls the "
    "visual presentation such as layout, colors, and fonts, and JavaScript adds interactivity and dynamic "
    "behavior by manipulating the page and responding to user events.",
    "HTML,CSS,JavaScript,structure,styling,interactivity,DOM")

add("Frontend Developer", "Easy", "What is the DOM?",
    "The Document Object Model, or DOM, is a programming interface that represents an HTML document as a "
    "tree of objects, allowing JavaScript to access, modify, add, or remove elements, attributes, and "
    "content dynamically.",
    "DOM,Document Object Model,tree structure,element,node,JavaScript")

add("Frontend Developer", "Easy", "What is the difference between inline, block, and inline-block elements in CSS?",
    "A block element takes up the full width available and starts on a new line, an inline element only "
    "takes up as much width as its content and does not force a new line, and inline-block behaves like "
    "an inline element in flow but allows setting width and height like a block element.",
    "block,inline,inline-block,CSS,display property,layout")

add("Frontend Developer", "Easy", "What are semantic HTML elements and why are they important?",
    "Semantic HTML elements, like header, nav, article, and footer, clearly describe their meaning and "
    "purpose to both the browser and developers, improving accessibility for screen readers, search "
    "engine optimization, and code readability compared to generic div and span elements.",
    "semantic HTML,accessibility,SEO,header,nav,article,footer")

add("Frontend Developer", "Easy", "What is responsive web design?",
    "Responsive web design is an approach that makes web pages render well across a variety of devices "
    "and screen sizes by using flexible layouts, relative units, media queries, and responsive images so "
    "content adapts automatically instead of requiring separate versions for each device.",
    "responsive design,media query,flexible layout,viewport,mobile-first")

add("Frontend Developer", "Easy", "What is the difference between var, let, and const in JavaScript?",
    "var is function-scoped and can be redeclared and updated, let is block-scoped and can be updated "
    "but not redeclared in the same scope, and const is block-scoped and cannot be reassigned after "
    "initialization, though objects and arrays declared with const can still have their contents "
    "modified.",
    "var,let,const,block scope,function scope,hoisting,reassignment")

add("Frontend Developer", "Medium", "Explain CSS Flexbox and its main properties.",
    "Flexbox is a one-dimensional layout model that arranges items in a row or column and distributes "
    "space among them. Key properties include display: flex on the container, justify-content to align "
    "items along the main axis, align-items to align items along the cross axis, and flex-grow, "
    "flex-shrink, and flex-basis to control individual item sizing.",
    "flexbox,justify-content,align-items,flex-grow,flex-shrink,main axis")

add("Frontend Developer", "Medium", "What is the virtual DOM and how does it improve performance?",
    "The virtual DOM is an in-memory, lightweight copy of the real DOM used by libraries like React. When "
    "state changes, a new virtual DOM tree is created and compared to the previous one through a process "
    "called diffing, and only the actual differences are applied to the real DOM, minimizing costly "
    "direct DOM manipulations and improving rendering performance.",
    "virtual DOM,diffing,reconciliation,React,performance,rendering")

add("Frontend Developer", "Medium", "What is event delegation in JavaScript?",
    "Event delegation is a technique where a single event listener is attached to a parent element "
    "instead of individual child elements, taking advantage of event bubbling so that events triggered "
    "on children are handled by the parent, improving performance and simplifying handling of dynamically "
    "added elements.",
    "event delegation,event bubbling,event listener,parent element,DOM")

add("Frontend Developer", "Medium", "What is the difference between CSS Grid and Flexbox?",
    "Flexbox is designed for one-dimensional layouts, arranging items in a single row or column, while "
    "CSS Grid is designed for two-dimensional layouts, allowing precise control over both rows and "
    "columns simultaneously, making Grid better suited for overall page layout and Flexbox better suited "
    "for aligning items within a component.",
    "CSS Grid,Flexbox,two-dimensional,one-dimensional,layout,rows,columns")

add("Frontend Developer", "Medium", "Explain what a Single Page Application (SPA) is and its advantages and disadvantages.",
    "A Single Page Application loads a single HTML page and dynamically updates content as the user "
    "interacts with the app, without full page reloads, typically using client-side routing. Advantages "
    "include a smoother, faster user experience and reduced server load, while disadvantages include "
    "slower initial load time, SEO challenges, and increased client-side complexity.",
    "SPA,single page application,client-side routing,SEO,initial load,user experience")

add("Frontend Developer", "Medium", "What are Promises in JavaScript and how do they relate to async/await?",
    "A Promise is an object representing the eventual completion or failure of an asynchronous operation, "
    "with states of pending, fulfilled, or rejected, and methods like .then() and .catch() to handle "
    "results. async/await is syntactic sugar built on top of Promises that allows asynchronous code to be "
    "written in a more synchronous, readable style while still being non-blocking.",
    "Promise,async await,pending,fulfilled,rejected,asynchronous,then catch")

add("Frontend Developer", "Hard", "Explain how browser rendering works from receiving HTML to displaying pixels.",
    "The browser parses HTML into a DOM tree and CSS into a CSSOM tree, combines them into a render tree "
    "containing only visible elements, performs layout to calculate the exact size and position of each "
    "element, then paints the pixels onto the screen, and finally composites layers together, with "
    "JavaScript execution and reflows potentially interrupting this pipeline.",
    "DOM,CSSOM,render tree,layout,paint,composite,rendering pipeline")

add("Frontend Developer", "Hard", "How would you optimize a web application's performance and loading speed?",
    "Performance can be optimized by minimizing and compressing JavaScript and CSS, lazy loading images "
    "and non-critical resources, using code splitting to reduce initial bundle size, leveraging browser "
    "caching and a content delivery network, optimizing critical rendering path, and reducing unnecessary "
    "re-renders in frameworks through techniques like memoization.",
    "performance optimization,lazy loading,code splitting,caching,CDN,memoization,bundle size")

add("Frontend Developer", "Hard", "What is Cross-Site Scripting (XSS) and how do you prevent it in frontend applications?",
    "Cross-Site Scripting is a security vulnerability where an attacker injects malicious scripts into a "
    "web page that execute in other users' browsers, potentially stealing data or hijacking sessions. It "
    "can be prevented by properly escaping and sanitizing user input before rendering it, using "
    "frameworks that auto-escape content, implementing a Content Security Policy, and avoiding unsafe "
    "practices like directly injecting raw HTML.",
    "XSS,cross-site scripting,sanitization,Content Security Policy,security,user input")

add("Frontend Developer", "Hard", "Explain state management in modern frontend frameworks and when you would use a global store.",
    "State management refers to how an application tracks and updates data over time. Local component "
    "state suffices for isolated UI concerns, but as applications grow, shared state needed across many "
    "unrelated components benefits from a centralized global store, such as Redux or Context API, which "
    "provides a single source of truth, predictable updates, and easier debugging at the cost of "
    "additional boilerplate and complexity.",
    "state management,global store,Redux,Context API,single source of truth,component state")


# =========================================================
# BACKEND DEVELOPER
# =========================================================
add("Backend Developer", "Easy", "What is the role of a backend developer?",
    "A backend developer builds and maintains the server-side logic of an application, including "
    "databases, APIs, authentication, and business logic, ensuring data is processed, stored, and served "
    "correctly to the frontend or other client applications.",
    "server-side,API,database,authentication,business logic,backend")

add("Backend Developer", "Easy", "What is the difference between GET and POST HTTP methods?",
    "GET is used to retrieve data from a server, is idempotent, and typically sends parameters in the "
    "URL, while POST is used to submit data to be processed or stored, is not idempotent by default, and "
    "sends data in the request body, making it suitable for creating resources.",
    "GET,POST,HTTP method,idempotent,request body,URL parameters")

add("Backend Developer", "Easy", "What is middleware in the context of web frameworks?",
    "Middleware is software that sits between the incoming request and the final route handler, allowing "
    "developers to execute code such as logging, authentication, or request parsing before the request "
    "reaches its destination or before the response is sent back to the client.",
    "middleware,request,response,handler,logging,authentication")

add("Backend Developer", "Easy", "What is the difference between SQL and NoSQL databases?",
    "SQL databases are relational, use structured schemas with tables and rows, and enforce ACID "
    "properties, making them suitable for structured data with complex relationships, while NoSQL "
    "databases are non-relational, often schema-less, and designed for flexibility and horizontal "
    "scalability, making them suitable for unstructured or rapidly evolving data.",
    "SQL,NoSQL,relational,schema,ACID,scalability,database")

add("Backend Developer", "Easy", "What is an HTTP status code and what do 200, 404, and 500 mean?",
    "An HTTP status code indicates the result of a client's request to a server. A 200 status means the "
    "request succeeded, a 404 status means the requested resource was not found, and a 500 status "
    "indicates an internal server error occurred while processing the request.",
    "HTTP status code,200,404,500,server error,not found")

add("Backend Developer", "Easy", "What is the purpose of environment variables in backend applications?",
    "Environment variables store configuration values such as database credentials, API keys, and "
    "environment-specific settings outside the source code, allowing applications to be configured "
    "differently across development, testing, and production environments without changing the codebase.",
    "environment variable,configuration,API key,credentials,deployment")

add("Backend Developer", "Medium", "Explain the concept of RESTful API design principles.",
    "RESTful API design treats resources as nouns accessed through standard HTTP methods, uses "
    "predictable, hierarchical URIs, is stateless so each request contains all necessary information, "
    "uses appropriate HTTP status codes to indicate results, and typically returns data in a standard "
    "format like JSON, promoting scalability and simplicity.",
    "REST,resource,stateless,HTTP methods,URI,JSON,status codes")

add("Backend Developer", "Medium", "What is database indexing and how does it improve performance?",
    "A database index is a data structure, often a B-tree, that stores a sorted reference to table rows "
    "based on one or more columns, allowing the database to locate rows much faster than scanning the "
    "entire table. Indexes speed up read queries significantly but add overhead to write operations since "
    "the index must be updated on every insert, update, or delete.",
    "index,B-tree,query performance,read,write overhead,database")

add("Backend Developer", "Medium", "What is the difference between authentication and authorization?",
    "Authentication verifies the identity of a user, confirming they are who they claim to be, typically "
    "through credentials like a password or token, while authorization determines what an authenticated "
    "user is permitted to do, controlling access to specific resources or actions based on roles or "
    "permissions.",
    "authentication,authorization,identity,permissions,roles,access control")

add("Backend Developer", "Medium", "Explain caching strategies used in backend systems.",
    "Common caching strategies include in-memory caching with tools like Redis or Memcached for "
    "frequently accessed data, cache-aside where the application checks the cache first and falls back "
    "to the database on a miss, write-through where data is written to cache and database "
    "simultaneously, and setting appropriate expiration policies to balance freshness with performance.",
    "caching,Redis,Memcached,cache-aside,write-through,expiration policy")

add("Backend Developer", "Medium", "What is a message queue and why would you use one?",
    "A message queue is a component that allows different parts of a system to communicate "
    "asynchronously by sending messages that are stored until a consumer processes them, decoupling "
    "producers and consumers, improving reliability, enabling load leveling, and supporting scalable, "
    "event-driven architectures using tools like RabbitMQ or Kafka.",
    "message queue,asynchronous,producer,consumer,RabbitMQ,Kafka,decoupling")

add("Backend Developer", "Medium", "What is connection pooling in database management?",
    "Connection pooling maintains a pool of reusable database connections that applications can borrow "
    "and return rather than opening and closing a new connection for every request, reducing the "
    "overhead of connection establishment and improving application performance and scalability under "
    "load.",
    "connection pooling,database connection,overhead,scalability,reuse")

add("Backend Developer", "Hard", "How would you design a system to handle rate limiting for an API?",
    "Rate limiting can be implemented using algorithms like token bucket, which allows bursts up to a "
    "capacity while refilling tokens at a fixed rate, or sliding window counters that track requests "
    "within a rolling time frame, typically storing counters in a fast in-memory store like Redis so "
    "limits can be checked and enforced consistently across distributed server instances.",
    "rate limiting,token bucket,sliding window,Redis,API,distributed system")

add("Backend Developer", "Hard", "Explain database sharding and its challenges.",
    "Database sharding partitions data horizontally across multiple database instances based on a shard "
    "key, allowing a system to scale beyond the capacity of a single server. Challenges include choosing "
    "an effective shard key to avoid hotspots, handling cross-shard queries and joins, maintaining "
    "consistency during resharding, and managing increased operational complexity.",
    "sharding,shard key,horizontal partitioning,hotspot,cross-shard query,scalability")

add("Backend Developer", "Hard", "What strategies would you use to ensure idempotency in a payment processing API?",
    "Idempotency can be ensured by requiring clients to send a unique idempotency key with each request, "
    "storing the result of processed requests keyed by that identifier, and returning the previously "
    "stored result if the same key is received again instead of reprocessing the payment, preventing "
    "duplicate charges caused by retries or network failures.",
    "idempotency,idempotency key,payment processing,duplicate request,retry")

add("Backend Developer", "Hard", "How would you design a scalable backend architecture for a high-traffic application?",
    "A scalable backend would use horizontal scaling behind a load balancer, stateless application "
    "servers so any instance can handle any request, a caching layer to reduce database load, database "
    "read replicas or sharding for data scalability, asynchronous processing with message queues for "
    "heavy tasks, and monitoring and auto-scaling to respond to traffic changes dynamically.",
    "load balancer,horizontal scaling,stateless,read replica,caching,auto-scaling,architecture")
