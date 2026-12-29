# Will I Like This Book?

Average ratings don't tell me whether *I* will like a book. This agent
searches reviews, finds why readers disagree and compares that with
my taste.

## How it works
Python, Claude Agent SDK (Haiku) and web search.
My taste profile lives in a text file.

## Results (15 books I'd read)
| Method | Correct |
|---|---|
| Agent v1 | 7/15 |
| Agent v2 | 10/15 |
| Goodreads rating of 4.0+ | 8/15 |
| Always guess "liked" | 8/15 |

## What I changed
v1 often rejected books I liked. I told v2 that one disliked trait
is not a dealbreaker.

## Limitations
Small sample, one run per version, and v2 was tested on the same
books used to design the change.

## Next steps
Test on new books and add an Open Library lookup.