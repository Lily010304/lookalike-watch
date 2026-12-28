# lookalike-watch
Ranks domains that imitate a brand, with the reason: swapped or Cyrillic characters, one typo, other endings, the brand inside a longer name, and bait words like "login".

Run: `python lookalike.py yourbrand.com` · Test: `python -m unittest`

Python standard library only. It scores a list you supply (for example from certificate transparency logs); it does not collect domains or check what they host.
