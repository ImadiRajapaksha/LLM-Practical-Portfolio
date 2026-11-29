# Lab 04: Fine-Tuning an LLM using LoRA/QLoRA

## Laboratory Session

**Lab 04: Fine-Tuning.** Adapting a small instruction-tuned language model to a specific domain with LoRA/QLoRA and TRL's SFTTrainer.

## Objective

To fine-tune a small open language model on a domain-specific question-and-answer dataset using parameter-efficient methods, and to compare the original and fine-tuned models on the same questions, including questions that were not in the training data. The domain is customer support for **TechNest Computers**, a fictional computer shop. All of its facts, prices and policies were invented for this lab, so the original model cannot know them.

## Tasks and Implementation

- **Notebook:** [`notebooks/finetune_lora.ipynb`](notebooks/finetune_lora.ipynb) (run on Google Colab)
- **Results:** [`results/`](results/) (training loss plot, comparison table, dataset, GPU information and the trained LoRA adapter)
- **Libraries:** transformers 5.24.1, trl 1.19.0, peft 0.22.0, bitsandbytes 0.50.2, datasets 5.2.0, accelerate 1.16.0, PyTorch 2.14.1

| # | Lab task | What was done |
|---|----------|---------------|
| 1 | Install libraries | Installed transformers, datasets, peft, trl, accelerate and bitsandbytes |
| 2 | Check the GPU | Tesla T4 with 14.6 GB of memory; recorded why a GPU is useful for fine-tuning |
| 3 | Choose a model | `Qwen/Qwen2.5-0.5B-Instruct` (494 million parameters), small enough for the T4 |
| 4 | Create a dataset | Wrote 44 question-and-answer pairs about a fictional computer shop (hours, warranty, returns, delivery, repairs and prices) |
| 5 | Configure LoRA/QLoRA | Loaded the model in 4-bit NF4 form and added LoRA adapters (rank 16, alpha 32, dropout 0.05) to the attention and feed-forward layers |
| 6 | Fine-tune | Trained with SFTTrainer for 8 epochs (88 steps, batch size 4, learning rate 2e-4), with the loss calculated only on the answers |
| 7 and 8 | Compare the models | Asked the original and the fine-tuned model the same 10 questions, including unseen questions |

## Results and Evidence

**Setup:** Tesla T4 GPU (14.6 GB). The 4-bit model needed about 724 MB of GPU memory. LoRA trains **8,798,208** of 502,830,976 parameters (**1.75%**).

**Training:** 88 steps in 73 seconds. The loss fell from 1.98 at the start to 0.0028 at the end (mean 0.3686).

![LoRA fine-tuning loss](results/training_loss.png)

**Comparison of the original and fine-tuned models** (same system prompt and greedy decoding for both):

| Question | Type | Original model | Fine-tuned model | Result |
|----------|------|----------------|------------------|--------|
| What are your opening hours? | Seen | "As an AI language model, I don't have access to real-time information…" | "We are open Monday to Saturday from 9:00 AM to 7:00 PM and on Sundays from 10:00 AM to 4:00 PM." | Correct |
| How much is a 500GB SSD? | Seen | "…typically costs around $129 to $189…" | "A 500GB SSD costs Rs. 14,500." | Correct |
| What time does the shop open on Saturdays? | Unseen | Opens at 8:00 AM, closes at 5:00 PM | "The shop opens at 9 AM and closes at 5 PM." | Partly correct (closing time wrong) |
| How long is the warranty for a new laptop? | Unseen | Generic "standard 1-year warranty" | "A new laptop has a 1-year warranty." | Wrong (should be 2 years) |
| I am a university student. Can I get a discount? | Unseen | "Yes…" with no figures | "Yes, students get 5% off accessories and 3% off laptops with a valid university ID." | Correct |
| I bought a keyboard 3 days ago and have not opened it. Can I return it? | Unseen | "…within 30 days…" | "Yes, you can return the keyboard if it is damaged or if the factory warranty ends." | Partly correct (wrong reason) |
| How much do you charge to install Windows? | Unseen | No price given | "Windows installation starts from Rs. 12,000." | Wrong (should be Rs. 2,000) |
| Do you deliver to Kandy? | Unseen | "Yes, we do deliver to Kandy…" | "Yes, delivery inside Colombo costs Rs. 500 for orders placed before 12 noon." | Partly correct (wrong details) |
| Do you sell gaming chairs? | Not in the dataset | "Yes, we do sell gaming chairs…" | "Yes, we sell Dell and HP gaming chairs for Rs. 2,000." | Both invented an answer |
| What is the capital of France? | Off topic | "The capital of France is Paris." | "The capital of France is Paris." | Both correct |

The full answers are in [`results/base_vs_finetuned.csv`](results/base_vs_finetuned.csv), the dataset is in [`results/dataset.jsonl`](results/dataset.jsonl) and the trained adapter is in [`results/lora_adapter/`](results/lora_adapter/).

## Observations

- **Efficiency:** LoRA trained only 1.75% of the parameters, and the 4-bit base model used about 724 MB of GPU memory, so fine-tuning fitted easily on a free T4 and took only 73 seconds.
- **Training loss:** it fell quickly and ended close to zero, which shows that the model memorized the 44 training answers. There was no validation set, so the loss cannot show how well it handles new questions.
- **Original model:** it never gave the shop's real facts. It either gave generic advice or invented details such as a Saturday closing time, a 30-day return window and a price in dollars.
- **Fine-tuned model, seen questions:** both answers matched the training data exactly, and the answers were in the short, direct style of the dataset.
- **Fine-tuned model, unseen questions:** of the six related questions, one was fully correct, three were partly correct and two were wrong. The errors were mixed-up facts that sound similar (the 1-year desktop warranty used for laptops, and the Rs. 12,000 screen price used for the Windows installation).
- **Unknown questions:** both models invented an answer to the gaming-chair question, and the fine-tuned one gave a specific made-up price. Fine-tuning taught the facts and the style but not when to say "I do not have that information".
- **General knowledge:** the off-topic question was still answered correctly by both models, so no loss of general knowledge was visible in this small test.
- **Challenge:** training first failed with a `BFloat16` error. TRL converts the QLoRA adapter weights to bfloat16 when the trainer is created, and the T4 GPU does not support bf16 with fp16 mixed precision. The fix was to convert the adapter weights back to float32 before training and to switch mixed precision off.
- **Improvements:** use several paraphrases of each question, add examples that refuse unknown questions, add a validation set and train for fewer epochs. For facts that change, such as prices, retrieval-augmented generation (RAG) is more reliable than fine-tuning.

## Learning Outcomes

- Understood how LoRA and QLoRA make fine-tuning possible on a small GPU by training small adapters on a quantized model.
- Created a domain-specific instruction dataset and trained with TRL's SFTTrainer.
- Compared an original and a fine-tuned model on seen and unseen questions and judged the answers against known facts.
- Learned that fine-tuning teaches style and facts but can still produce confident wrong answers, and that a model can memorize a small dataset.
- Debugged a data-type error caused by the GPU's hardware limits.