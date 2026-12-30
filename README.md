# llm_from_scratch

llm (i guess a gpt 2-style transformer is more accurate) from scratch to unslopify my brain and learn cs ml ai everything 
main goals: refresh understanding of transformer architecture, learn python and pytorch
rules for me: i literally have to write everything from scratch (except basic arithmetic), i will use pytorch and numpy to verify my work, i cant use ai to help me ( must read literature by myself )

## planning

## transformer architecture broadly
1. input (prompt in text)
2. tokenizer (turn text into tokens)
3. token embedding (turn token into embedding vector that ideally turns the semantic meaning of the token into numerical values)
4. positional encoding (add information relating to how tokens are positioned in relation to one another)
5. normalization
6. many transformer blocks (see below)
8. layer normalization
9. linear projection (turns embeddings into logits)
10. softmax (turns logits into probabilities)
11. output (select an output token considering temperature, etc.)

## transformer block architecture
1. layer normalization
2. multiheaded attention (Q, K, V, softmax, etc; might be masked if training)
3. add and normalization (technically not just a simple add but wtv)
4. feed forward loop / mlp
5. add and normalization
6. repeat N times

## model characteristics
1. sequence length: 16
2. vocab size: 65 (26 lower case + 26 upper case + 10 punctuation + 1 number (only 3 for some reason) + 2 whitespace)
3. embedding dimension: 32
4. attention dimension: 8
5. num of attention heads: 4

## steps i will do this in (X denotes complete)
1. make a internal library from scratch for more low level operations (scalar, vector, matrix operations, nn operations)
2. smaller basic models (lin reg, MLP)
3. tokenizer
4. embeddings stuff
5. attention basics
6. multiheaded attention
7. full transformer block
8. full gpt architecture
9. make training happen
11. experiment further (optimization, etc. TBD)
