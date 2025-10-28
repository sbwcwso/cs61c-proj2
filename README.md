# fa20-proj2-starter

```
.
├── inputs (test inputs)
├── outputs (some test outputs)
├── README.md
├── src
│   ├── argmax.s (partA)
│   ├── classify.s (partB)
│   ├── dot.s (partA)
│   ├── main.s (do not modify)
│   ├── matmul.s (partA)
│   ├── read_matrix.s (partB)
│   ├── relu.s (partA)
│   ├── utils.s (do not modify)
│   └── write_matrix.s (partB)
├── tools
│   ├── convert.py (convert matrix files for partB)
│   └── venus.jar (RISC-V simulator)
└── unittests
    ├── assembly (contains outputs from unittests.py)
    ├── framework.py (do not modify)
    └── unittests.py (partA + partB)
```


## Here's what I did in project 2:

最后使用 mnist 中的数据集时，注意需要取消 venus 默认的最大运行步数的限制，其参数为 `-ms, --maxsteps MaxSteps  Sets the max number of steps to allow (negative to not care).` ，我用的 venus 版本默认是 `500000` 步，这明显低于 mnist 中矩阵乘法运算所需要的步数。


按照提示编写相应的汇编函数即可，注意 risc-v 函数调用时对寄存器的相关约定。
整体上不是太难，碰到问题可用 venus 调试解决。不过最后一个整合到一起 `classify` 没有找到用 venus 传递命令行参数的方法，就只能从代码本身进行分析了，不过有前面几个函数的经验，这个整合相对比较简单，应该也不会再出错了。

