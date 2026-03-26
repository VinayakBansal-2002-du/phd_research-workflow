# Literature Notes: Transformer Architectures

## 1. Attention Is All You Need
**Full Citation:** Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., ... & Polosukhin, I. (2017). *Attention is all you need*. Advances in neural information processing systems, 30.

**Key Notes:**
* Introduced the **Transformer** architecture, moving away from Recurrent Neural Networks (RNNs).
* Replaces recurrence with **Self-Attention** mechanisms to allow for massive parallelization.
* Formed the foundation for models like GPT, BERT, and modern LLMs.

---

## 2. An Image is Worth 16x16 Words (ViT)
**Full Citation:** Dosovitskiy, A., Beyer, L., Kolesnikov, A., Weissenborn, D., Zhai, X., Unterthiner, T., ... & Houlsby, N. (2020). *An image is worth 16x16 words: Transformers for image recognition at scale*. arXiv preprint arXiv:2010.11929.

**Key Notes:**
* Proved that the Transformer architecture can be applied directly to **Computer Vision**.
* Breaks an image into fixed-size **patches** (like 16x16 pixels) and treats them like words in a sentence.
* Performs better than traditional Convolutional Neural Networks (CNNs) when trained on very large datasets.

---

## 3. ViViT: A Video Vision Transformer
**Full Citation:** Arnab, A., Dehghani, M., Heigold, G., Sun, C., Lučić, M., & Schmid, C. (2021). *ViViT: A Video Vision Transformer*. Proceedings of the IEEE/CVF International Conference on Computer Vision, 6836-6846.

**Key Notes:**
* Extends the ViT model to handle **Video data**.
* Explores different ways to extract "spatio-temporal" tokens from video frames.
* Shows how to efficiently process the temporal (time) dimension in videos using attention.