# Research: Pairing with a LLM to code (GPT 5 mini).

From a research perspective, this session demonstrates a successful use of an LLM as a collaborative pair programmer.

The user here is me and this the conversations and executions were taken using the OpenAI LLM model GPT 5 mini.

1. The user incrementally built a robust, production-grade Python module.
The LLM provided design guidance, thread-safe implementation, testing, and documentation.

2. Prompt framing and iterative queries were key to extracting both technical correctness and educational explanations.

3. The session illustrates how non-technical prompts can be translated into professional-grade code via an LLM, expanding accessibility.


Chat Analysis: User Interaction with LLM for Pair Coding

1. User Approach in Using the LLM:

The user employed a progressive, iterative, and role-oriented approach, which is characteristic of advanced pair programming with LLMs:

a. Role framing:
The user explicitly instructed the LLM to assume the role of an expert software engineer with 10 years of experience.
This helped the LLM provide production-grade solutions with design considerations, efficiency, and thread safety.

b. Incremental code refinement:
The user started with a small code snippet and requested specific structural changes (doubly-linked list).
The user then progressively requested enhancements: tail pointer, reverse printing, heterogeneous data support, and finally comprehensive testing.

c. Iterative testing guidance:
The user presented small example cases (e.g., linked_list.append("A"), linked_list.append(1)) to test functionality and requested next test cases incrementally.
This reflects a step-by-step validation workflow, using the LLM both as a code generator and as a test design assistant.

d. Prompt engineering:
The user explored different ways to frame instructions for efficiency:
Explicit, technical prompts requesting production-level features and testing.
Non-technical prompts to accommodate beginners, showing interest in LLM translation of plain language to Python code.

Final integration:
The user requested a fully integrated script with implementation, tests, and documentation in one place — essentially using the LLM as a co-developer for a complete module.


Observation and Result:


Phase 1:
In a project file without any memory access the following prompt was first used to give a role to the LLM -
"Your role in this chat is that you are an expert software engineer with 10 years of developing complex softwares and software architectures."

Phase 2:
The Code snippet (primary linked list) was given and assigned a task to make it doubly linked list.

Phase 3: 
After the LLM generated the code for doubly LL, 3 test cases were sent seperately, the LLM adjusted the code where it was needed to successfully run each test cast.

Phase 4: 
The LLM was asked to collect all the test cases and to rewrite the code for doubly and add all the test cases. 

Phase 5:
The LLM was asked to write a prompt that could have made this conversation and executions more efficeint. 

The LLM replied with the following prompts for more effieceint pair coding with the LLM for this specific task:

Techinical prompt: 
You are a senior software engineer with 10 years of experience designing production-grade Python code.
Write a thread-safe doubly-linked list class that supports:

1. Append operation (O(1))
2. Forward and reverse traversal
3. Optional maximum size
4. Heterogeneous data (strings, numbers, objects)
5. Proper handling of length validation without crashing on non-iterables
Full documentation in code explaining design decisions, thread safety, and usage

Additionally, include a comprehensive test suite within the same script that covers:

1. Heterogeneous data insertion
2. Forward and reverse printing
3. Max size enforcement
4. Thread safety with concurrent appends
5. Large data performance (e.g., 10,000 elements)

The tests should print expected outcomes and validate correctness.
Write it as a self-contained Python script ready to run.


Then the LLM was asked to produce a prompt were the user is not aware of the techinical terms for testing but wants similar results. The LLM provided the following prompt:


Non technical prompt: 
I want a program in Python that makes a list where each item knows the one before it and the one after it (like a chain you can go forward and backward).
The program should let me add things to the list and show me the list from start to end and from end to start.
I also want it to work safely if more than one part of the program is adding things at the same time.
Please include examples in the same program that show:

Adding different kinds of things like letters, numbers, and small decimals
Printing the list forward and backward
Trying to add more items than a set limit (should show an error)
Adding lots of items to see it still works fast
The program should print the results so I can see it working.

