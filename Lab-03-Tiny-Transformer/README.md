# Lab 03: Developing a Tiny Transformer Language Model

## Laboratory Session

**Lab 03: Tiny Transformer.** Building, training and evaluating a small GPT-style language model on the TinyStories dataset.

## Objective

To understand how a transformer language model works by building one from its basic parts: token and positional embeddings, masked multi-head self-attention, feed-forward layers, residual connections and layer normalization. The model is trained for next-character prediction, evaluated with validation loss and perplexity, used to generate stories, and tested with different numbers of layers, heads and training steps.

## Tasks and Implementation

- **Notebook:** [`notebooks/tiny_transformer.ipynb`](notebooks/tiny_transformer.ipynb) (run on Google Colab with a T4 GPU)
- **Results:** [`results/`](results/) (loss curves, experiment table and chart, generated stories and the saved model)
- **Libraries:** PyTorch, Hugging Face Datasets, Matplotlib, Pandas

| # | Lab task | What was done |
|---|----------|---------------|
| 1 | Load the dataset | Streamed `roneneldan/TinyStories` from Hugging Face and took 5,000 training and 500 validation stories; displayed example stories and plotted story lengths |
| 2 | Preprocess the text | Joined the stories with blank lines and built a character-level tokenizer with a vocabulary of 90 characters |
| 3 | Prepare training data | Created random input sequences of 128 characters, with the next character at each position as the target (batch size 64) |
| 4 | Build the transformer | Implemented token and positional embeddings, masked multi-head self-attention, feed-forward layers with GELU, residual connections and layer normalization in PyTorch |
| 5 | Initialize the model | 4 layers, 4 heads, 256-dimensional embeddings and dropout of 0.1 (3.24 million parameters); cross-entropy loss and the AdamW optimizer (learning rate 1e-3) |
| 6 | Train the model | 4,000 steps (about 7.8 epochs) with forward pass, loss, backpropagation, gradient clipping and parameter updates |
| 7 | Monitor training | Recorded training and validation loss every 250 steps and plotted the loss curves |
| 8 | Evaluate the model | Calculated validation loss and perplexity over 200 validation batches |
| 9 | Generate stories | Generated text from three starting prompts and at three temperatures |
| 10 | Experiment with settings | Trained 7 smaller models with different numbers of layers, heads and training steps, and compared loss and generated text |
| 11 | Save the model | Saved the model weights, configuration and vocabulary, then reloaded the model and generated text to check it works |

## Results and Evidence

**Training setup:** about 4.2 million characters of training text, a vocabulary of 90 characters, a context length of 128 characters, 3.24 million parameters, 4,000 training steps in about 5 minutes on a Colab T4 GPU.

**Training and validation loss:**

![Training and validation loss](results/loss_curves.png)

| Step | Training loss | Validation loss |
|-----:|--------------:|----------------:|
| 0 | 4.5928 | 4.5983 |
| 250 | 1.6576 | 1.6142 |
| 1,000 | 1.0412 | 1.0189 |
| 2,000 | 0.9129 | 0.8859 |
| 4,000 | 0.8261 | 0.8190 |

**Final evaluation:** validation loss **0.8186** and perplexity **2.27**. Guessing characters at random would give a perplexity of 90.

**Generated text** (prompt "Once upon a time", temperature 0.4):

> Once upon a time, there was a little boy named Timmy. Timmy loved to play outside in the park with his friends. One day, Timmy's mom told him that he was worried to be careful when he saw a bright cat called Timmy. Timmy was very happy and said that he was so happy.

More generated stories and the temperature comparison are in [`results/generated_samples.txt`](results/generated_samples.txt).

**Model setting experiments** (each trained once, all evaluated on the same validation data):

| Experiment | Layers | Heads | Steps | Parameters (M) | Val loss | Perplexity |
|------------|-------:|------:|------:|---------------:|---------:|-----------:|
| 1 layer | 1 | 4 | 1,000 | 0.87 | 1.1669 | 3.21 |
| 2 layers | 2 | 4 | 1,000 | 1.66 | 1.0586 | 2.88 |
| 4 layers | 4 | 4 | 1,000 | 3.24 | 1.0142 | 2.76 |
| 1 head | 4 | 1 | 1,000 | 3.24 | 1.0687 | 2.91 |
| 8 heads | 4 | 8 | 1,000 | 3.24 | 1.0108 | 2.75 |
| 300 steps | 4 | 4 | 300 | 3.24 | 1.4743 | 4.37 |
| 2000 steps | 4 | 4 | 2,000 | 3.24 | 0.8872 | 2.43 |

![Experiment results](results/experiment_results.png)

**Saved model:** [`results/model/`](results/model/) contains `model.pt` (weights), `config.json` (architecture settings) and `vocab.json` (character vocabulary).

## Observations

- **Learning curve:** the loss started at about 4.6, close to random guessing among 90 characters, and fell quickly during the first 1,000 steps. After that it improved slowly. The validation loss was slightly below the training loss throughout, so the model did not overfit, and it was still falling slightly at the end.
- **Perplexity:** a perplexity of 2.27 means the model is about as uncertain as choosing between two or three characters, compared with 90 for random guessing. This is a per-character value, so it cannot be compared directly with word-level models.
- **Generated text:** the model learned the style of TinyStories, including paragraphs, dialogue, character names and mostly correct spelling. It did not learn to keep a story coherent, and plots, characters and pronouns change between sentences. This is expected for a model with a 128-character context, 3.24 million parameters and 5,000 training stories.
- **Temperature:** at 0.4 the text was the most consistent but repetitive. At 1.0 it was more varied but less sensible. At 1.4 it produced invented, misspelled words.
- **Layers:** more layers lowered the loss (1.167, 1.059 and 1.014 for 1, 2 and 4 layers), with smaller gains each time.
- **Heads:** one head was clearly worse (1.069) than four (1.014). Eight heads (1.011) were not meaningfully different from four, because each setting was run only once.
- **Training steps:** this had the biggest effect (1.474 after 300 steps, 1.014 after 1,000 and 0.887 after 2,000). The 2,000-step run matched the main run at the same step, so the experiments were consistent.
- **Data quirk:** some generated text contains garbled characters (such as "â€œ") instead of quotation marks, because the training stories include quotation marks stored in a broken text encoding. Cleaning these characters before building the vocabulary would be a simple improvement.
- **Challenges:** the experiments used a single run per setting, so small differences are not conclusive.

## Learning Outcomes

- Built the components of a transformer language model in PyTorch and understood how they fit together.
- Understood how next-token prediction, cross-entropy loss and perplexity are used to train and evaluate a language model.
- Monitored training and validation loss to judge whether a model is learning and whether it overfits.
- Saw how the number of layers, attention heads and training steps affect loss and generated text.
- Understood how temperature controls the balance between consistent and varied output.
- Learned the limits of a very small model, including short context and incoherent stories.