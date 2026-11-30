---

id: long-short-term-memory  
title: Long Short-Term Memory (LSTM)  
sidebar_label: LSTM  
description: "This post delves into Long Short-Term Memory (LSTM), a type of recurrent neural network designed to overcome the vanishing gradient problem, enabling better learning of long-term dependencies in sequential data."  
tags: [machine learning, deep learning, lstm, rnn, neural networks, time series, NLP]

---

### Definition:
**Long Short-Term Memory (LSTM)** is a special type of Recurrent Neural Network (RNN) architecture designed to learn long-term dependencies. It addresses the vanishing gradient problem inherent in vanilla RNNs by introducing gates that regulate the flow of information through the network. LSTMs are particularly effective for tasks involving sequential data, such as time-series prediction, language modeling, and speech recognition.

### Video Explanation

<LiteYouTubeEmbed
  id="YCzL96nL7j0"
  params="autoplay=1&autohide=1&showinfo=0&rel=0"
  title="Long Short-Term Memory (LSTM), Clearly Explained"
  lazyLoad={true}
  webp
/>

### Characteristics:
- **Gated Architecture**:  
  LSTMs utilize gates (input, forget, output) to control which information is remembered, forgotten, or passed on to the next time step. This allows them to maintain relevant information over long sequences.
  
- **Memory Cell**:  
  The key feature of an LSTM is the memory cell, which retains information over arbitrary time intervals. The network can decide whether to keep or discard information at each time step.

- **Efficient Learning of Long-term Dependencies**:  
  Unlike vanilla RNNs, which struggle to retain long-term dependencies due to the vanishing gradient problem, LSTMs are explicitly designed to remember information over longer time periods.

### Components of LSTM:
1. **Cell State**:  
   The cell state is the LSTM’s "memory," which flows through the network with only minor linear interactions. It retains information over long sequences.
  
2. **Forget Gate**:  
   The forget gate decides what information from the cell state should be discarded. It uses a sigmoid function to output values between 0 and 1, where 0 means "completely forget" and 1 means "completely retain."

3. **Input Gate**:  
   The input gate controls which new information should be stored in the cell state. It consists of a sigmoid layer that decides which values to update and a tanh layer that creates new candidate values for updating the cell state.

4. **Output Gate**:  
   The output gate determines the output of the LSTM at each time step. It uses the updated cell state to compute the next hidden state, which is passed on to the next time step.

5. **Hidden State**:  
   The hidden state is the output of the LSTM for the current time step. It’s influenced by the output gate and the updated cell state.

### LSTM Architecture:
1. **Input Layer**:  
   Sequential data (e.g., words in a sentence, time-series data) is provided as input to the LSTM one time step at a time.

2. **LSTM Cell**:  
   Each time step is processed by an LSTM cell, which updates the hidden state and cell state based on the current input, the previous hidden state, and the previous cell state.

3. **Output Layer**:  
   The output can be generated at each time step (e.g., language translation or generation tasks) or after processing the entire sequence (e.g., sentiment analysis or time-series prediction).

### Types of LSTMs:
1. **Vanilla LSTM**:  
   The most basic form of LSTM, where information flows sequentially through the input, forget, and output gates for each time step.

2. **Bidirectional LSTM (BiLSTM)**:  
   This architecture consists of two LSTM layers that process the input in both forward and backward directions. It is especially useful for tasks where future context is as important as past context.

3. **Stacked LSTM**:  
   Multiple LSTM layers are stacked on top of each other, enabling the network to learn more complex and hierarchical patterns in the data.

4. **Peephole LSTM**:  
   In Peephole LSTMs, the gates also receive input from the cell state, allowing them to "peek" into the cell state during updates.

### Problem Statement:
Given sequential data such as time-series, text, or audio, the goal of an LSTM is to make accurate predictions by effectively capturing long-term dependencies while mitigating issues like vanishing gradients.

### Key Concepts:
- **Memory Cell**:  
  LSTMs maintain a memory cell that persists over time and can store relevant information while discarding irrelevant information through its gates.

- **Vanishing Gradient Problem**:  
  LSTMs help mitigate the vanishing gradient problem in vanilla RNNs, which makes them better suited for learning long-term dependencies.

- **Gates**:  
  LSTMs employ three main gates (forget, input, and output gates) to regulate the flow of information, ensuring that important information is remembered and unimportant information is forgotten.

- **Backpropagation Through Time (BPTT)**:  
  LSTMs use BPTT to update weights by propagating gradients back through the entire sequence. Due to the gating mechanism, LSTMs avoid the vanishing gradient problem better than traditional RNNs.

### Steps Involved:
1. **Input Data**:  
   Sequential data is fed into the LSTM one time step at a time.

2. **Gate Calculations**:  
   The forget, input, and output gates compute which information to retain, update, and output at each time step.

3. **Cell State Update**:  
   The cell state is updated using the information from the forget and input gates, deciding which information to keep or discard.

4. **Hidden State Calculation**:  
   The output gate computes the hidden state, which is used as the output for the current time step and passed to the next LSTM cell.

5. **Final Output**:  
   After processing the entire sequence, the final hidden state can be used for tasks like sequence classification, or intermediate outputs can be used for tasks like sequence generation.

### Split Criteria:
LSTMs process data in sequential order, using the previous hidden state and cell state at each time step to inform the current step’s calculations. They are particularly useful for tasks where maintaining information over long sequences is critical.

### Time Complexity:
- **Training Complexity**:  
  The time complexity of training an LSTM is proportional to the sequence length $T$, the size of the input $n$, and the number of hidden units $h$, and is approximately $O(T \cdot n \cdot h^2)$.

- **Prediction Complexity**:  
  For inference, the complexity depends on the sequence length, as LSTMs must process each time step sequentially.

### Space Complexity:
- **Space Complexity**:  
  LSTMs need memory proportional to the sequence length $T$ and the number of hidden units $h$, resulting in a space complexity of $O(T \cdot h)$.

### Example:
This small character-level example passes the original sentence through one LSTM unit and a fixed binary output layer. It is a forward-pass demonstration, not a trained sentiment model: the fixed weights make the gate calculations visible without a dataset or random initialization.

The original version assigned character IDs by iterating over `set(text)`, whose order can vary between Python processes. It also relied on randomly initialized TensorFlow weights and the default training shuffle, so repeated runs could produce different results. Its integer input had shape `(1, time)` even though an LSTM expects `(batch, time, features)`. Here, sorting the character vocabulary makes encoding stable, and each character is represented by one scalar feature. The hidden state `h` and cell state `c` are initialized inside `run_lstm` for every call. At each time step the input, forget, candidate, and output gates update `c` and `h`; those states are passed to the next character. No process-wide random settings are changed.

For a character feature $x_t$, the gates use the current input and previous hidden state: $i_t=\sigma(0.2x_t+0.1h_{t-1})$, $f_t=\sigma(0.1x_t+0.2h_{t-1})$, $g_t=\tanh(x_t+0.1h_{t-1})$, and $o_t=\sigma(0.1x_t+0.1h_{t-1})$. The cell and hidden states then update as $c_t=f_tc_{t-1}+i_tg_t$ and $h_t=o_t\tanh(c_t)$. A fixed sigmoid output layer converts the final hidden state to a score; scores above `0.5` are labeled positive.

```python
import math

def sigmoid(value):
    return 1.0 / (1.0 + math.exp(-value))


def run_lstm(text):
    vocabulary = sorted(set(text))
    char_to_idx = {char: index for index, char in enumerate(vocabulary)}
    hidden_state = 0.0
    cell_state = 0.0
    first_state = (hidden_state, cell_state)

    for position, char in enumerate(text):
        # A stable scalar feature in (0, 1] for this character-level example.
        x = (char_to_idx[char] + 1) / len(vocabulary)
        input_gate = sigmoid(0.2 * x + 0.1 * hidden_state)
        forget_gate = sigmoid(0.1 * x + 0.2 * hidden_state)
        candidate = math.tanh(x + 0.1 * hidden_state)
        output_gate = sigmoid(0.1 * x + 0.1 * hidden_state)

        cell_state = forget_gate * cell_state + input_gate * candidate
        hidden_state = output_gate * math.tanh(cell_state)
        if position == 0:
            first_state = (hidden_state, cell_state)

    score = sigmoid(10.0 * hidden_state - 2.0)
    sentiment = "Positive" if score > 0.5 else "Negative"
    return len(vocabulary), first_state, (hidden_state, cell_state), score, sentiment


text = "This movie was fantastic"
vocabulary_size, first_state, final_state, score, sentiment = run_lstm(text)
print(f"Input: {text!r}")
print(f"Vocabulary size: {vocabulary_size}")
print(f"First time step: h={first_state[0]:.6f}, c={first_state[1]:.6f}")
print(f"Final time step: h={final_state[0]:.6f}, c={final_state[1]:.6f}")
print(f"Predicted sentiment: {sentiment} (score={score:.6f})")

# Boundary: an empty sequence performs no updates and keeps the zero initial state.
_, _, boundary_state, boundary_score, boundary_sentiment = run_lstm("")
print(
    f"Boundary (empty input): h={boundary_state[0]:.6f}, "
    f"c={boundary_state[1]:.6f}"
)
print(
    f"Boundary prediction: {boundary_sentiment} "
    f"(score={boundary_score:.6f})"
)
```

Expected output:

```text
Input: 'This movie was fantastic'
Vocabulary size: 15
First time step: h=0.033752, c=0.067158
Final time step: h=0.234291, c=0.491843
Predicted sentiment: Positive (score=0.584898)
Boundary (empty input): h=0.000000, c=0.000000
Boundary prediction: Negative (score=0.119203)
```

The input sequence is the characters in `This movie was fantastic`; the sorted vocabulary maps each character to a stable scalar feature. The first state shows the result after the initial `T`; the final state is carried through all 24 characters. For an empty sequence there is no time step, so both states remain at their zero initial values and the output layer returns its baseline score. These hand-set weights illustrate LSTM state flow and a binary output; they are not evidence that a model has learned sentiment from data.

### Applications of LSTMs:
- **Natural Language Processing (NLP)**:  
  LSTMs are widely used in NLP tasks such as text generation, language translation, and sentiment analysis due to their ability to capture long-term dependencies in text.

- **Time-series Forecasting**:  
  LSTMs can predict future values in time-series data, making them valuable for financial forecasting, stock price prediction, and weather forecasting.

- **Speech Recognition**:  
  LSTMs process sequential audio data to recognize speech patterns and convert them into text.

- **Music Generation**:  
  LSTMs can generate new music by learning patterns from existing music sequences.

- **Video Analysis**:  
  LSTMs can analyze video sequences by processing frames in order and learning patterns over time.

### Conclusion:
Long Short-Term Memory (LSTM) networks are a powerful type of recurrent neural network that can capture long-term dependencies in sequential data. With their gated architecture, LSTMs overcome the vanishing
