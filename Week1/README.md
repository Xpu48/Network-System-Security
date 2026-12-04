# Week 1 – Introduction & Python Basics

## What I did

Worked through Python fundamentals in a Jupyter notebook: data types, conditionals, loops, functions, a password strength checker, a Caesar cipher and a Hangman game. I also researched three graduate roles and discussed career paths with a peer (`notes.txt`).

Lecture recap quiz: ![Week 1 quiz result](week1_quiz.png)

## Security principle

The Caesar cipher shows why classical ciphers are insecure. There are only 25 possible keys, so it can be broken instantly by trying them all. The password checker introduces the idea of enforcing complexity rules.

## Evidence

All notebook cells were run and their outputs are saved in `Week1.ipynb`.

## Reflection

The exercises were simple, but going back to them later showed me how easily edge cases are missed. My vowel checker reports any non-vowel as a consonant, including digits, symbols and empty input. In a security context, unvalidated input like this is exactly where bugs come from, so I now check that input is what I expect before processing it. The careers discussion made me realise that security skills matter beyond pure security roles, especially in the finance sector I'm interested in.

---
[Back to portfolio overview](../README.md)



