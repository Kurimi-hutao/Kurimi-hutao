[English](../README.md) · [中文主页](../README.zh-CN.md)  /  [Python](../scripts/interference.py)

# Two packets, one particle · 单粒子的双波包干涉

![Time slices of probability density from back to front](../assets/interference.svg)

Each curve is a snapshot of the probability density of **one particle** in a coherent superposition. Time runs from the back to the front. The two packets approach, form fringes, and separate under free evolution. The highlighted slice tracks time. The full plot remains visible when motion is disabled.

图中的每条曲线都是同一个粒子在某一时刻的概率密度。沿时间轴从后往前看，两个波包靠近、形成干涉条纹，再彼此穿过。横轴是位置，曲线相对于各自基线的高度是概率密度。

## Where do the dark fringes fall? · 暗纹在哪里？

At maximum overlap, choose the same real Gaussian envelope $g(x)$ for the two components. Their opposite momenta give opposite spatial phases. 在两束波包中心重合的时刻，两个分量的相位随位置反向变化。

$$
\psi(x,0)=\frac{g(x)(e^{ikx}+e^{-ikx})}{\sqrt{2(1+S)}}
=\sqrt{\frac{2}{1+S}}g(x)\cos(kx).
$$

Here $g(x)=(2\pi\sigma^2)^{-1/4}e^{-x^2/(4\sigma^2)}$ and $S=\exp(-2k^2\sigma^2)$ is the overlap. The two complex amplitudes cancel whenever the cosine vanishes. 此处 $S$ 为两个分量的内积，归一化时需要保留。余弦为零的地方，两项正好等大反向。

$$
x_n=\frac{(2n+1)\pi}{2k},\qquad n\in\mathbb Z,\quad k>0.
$$

With $k=4$ and $\sigma=1$, the two nodes nearest the origin are at $x=\pm\pi/8$. **Doubling $k$ halves the node spacing.** 把波数从 4 改为 8，暗纹间距就从约 0.7854 减至 0.3927。这个等间距公式只用于图中 $t=0$ 的切片。

## Free evolution · 自由演化

In units with $\hbar=m=1$, define $z=1+it/(2\sigma^2)$. Each component evolves as

$$
g_q(x,t)=\frac{(2\pi\sigma^2)^{-1/4}}{\sqrt{z}}\exp\left[-\frac{(x-qt)^2}{4\sigma^2z}+i(qx-q^2t/2)\right],\qquad q=\pm k.
$$

The script evaluates the exact density $|g_k+g_{-k}|^2/[2(1+S)]$ at 53 times. It checks normalization on a wider grid than the plotted window. 脚本直接计算解析解，用更宽的区间检验总概率。若大幅增加波数，记得同时扩大积分区间并加密网格，避免波包跑出边界或漏掉条纹。

## Reproduce · 复现

From the repository root, run the following with Python 3.9 or later. No packages are needed. 在仓库根目录运行以下命令即可重新生成头图，无需安装第三方库。

```bash
python scripts/interference.py
```

Change `K` in the script and run it again. Open `assets/interference.svg` in a browser to compare the results. 修改参数前可以先备份原图，方便比较。
