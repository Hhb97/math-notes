// 大学数学学习目录：面向高中毕业生，按「衔接 → 核心 → 题型 → 进阶」组织
window.NAV = [
  {
    id: 'gaoshu', title: '高等数学', desc: '从高中函数与极限直觉出发，走向导数、积分、级数与进阶分析',
    children: [
      { title: '入门衔接', children: [
        { title: '从高中数学到大学数学：变了什么', path: 'gaoshu/bridge' },
        { title: '极限的概念与计算', path: 'gaoshu/limit' },
        { title: '连续与间断', path: 'gaoshu/continuous' }
      ]},
      { title: '导数与积分', children: [
        { title: '导数与求导法则', path: 'gaoshu/derivative' },
        { title: '导数应用：单调、极值与最值', path: 'gaoshu/deriv-app' },
        { title: '不定积分与基本积分法', path: 'gaoshu/integral' },
        { title: '定积分与应用', path: 'gaoshu/definite' }
      ]},
      { title: '进阶主题', children: [
        { title: '多元函数与偏导数', path: 'gaoshu/multivar' },
        { title: '级数与幂级数', path: 'gaoshu/series' },
        { title: '微分方程入门', path: 'gaoshu/ode' },
        { title: '高数题型地图', path: 'gaoshu/map' }
      ]},
      { title: '进阶专题', children: [
        { title: '极限的严格语言：ε-N 与 ε-δ', path: 'gaoshu/epsilon' },
        { title: '方向导数、梯度与拉格朗日乘数', path: 'gaoshu/gradient' },
        { title: '重积分：二重与三重积分', path: 'gaoshu/multiple-integral' },
        { title: '曲线积分与曲面积分：场论三定理', path: 'gaoshu/curve-surface' },
        { title: '傅里叶级数', path: 'gaoshu/fourier' },
        { title: '空间向量与解析几何', path: 'gaoshu/space-geom' },
        { title: '泰勒展开与近似', path: 'gaoshu/taylor' }
      ]}
    ]
  },
  {
    id: 'xiandai', title: '线性代数', desc: '从解方程组出发，走向向量空间、特征值、二次型与矩阵分解',
    children: [
      { title: '入门衔接', children: [
        { title: '线性代数在学什么：从方程组开始', path: 'xiandai/bridge' },
        { title: '行列式', path: 'xiandai/determinant' },
        { title: '矩阵与运算', path: 'xiandai/matrix' }
      ]},
      { title: '核心工具', children: [
        { title: '逆矩阵与初等变换', path: 'xiandai/inverse' },
        { title: '向量、线性相关与秩', path: 'xiandai/vector' },
        { title: '向量空间、基与坐标', path: 'xiandai/space' },
        { title: '线性方程组与解的结构', path: 'xiandai/system' }
      ]},
      { title: '进阶主题', children: [
        { title: '特征值与特征向量', path: 'xiandai/eigen' },
        { title: '线代题型地图', path: 'xiandai/map' }
      ]},
      { title: '进阶专题', children: [
        { title: '内积空间与施密特正交化', path: 'xiandai/inner-product' },
        { title: '二次型与正定矩阵', path: 'xiandai/quadratic' },
        { title: '线性变换与矩阵表示', path: 'xiandai/linear-transform' },
        { title: '相似变换与 Jordan 标准形', path: 'xiandai/jordan' },
        { title: '奇异值分解 SVD', path: 'xiandai/svd' },
        { title: '最小二乘与正交投影', path: 'xiandai/least-squares' }
      ]}
    ]
  },
  {
    id: 'lisan', title: '离散数学', desc: '从逻辑与集合入手，走向图论、计数、证明方法与代数结构',
    children: [
      { title: '逻辑与集合', children: [
        { title: '离散数学在学什么：和连续数学有什么不同', path: 'lisan/bridge' },
        { title: '命题逻辑', path: 'lisan/logic' },
        { title: '谓词逻辑与量词', path: 'lisan/predicate' },
        { title: '集合与运算', path: 'lisan/set' },
        { title: '关系与函数', path: 'lisan/relation' }
      ]},
      { title: '图论与计数', children: [
        { title: '图论基础', path: 'lisan/graph' },
        { title: '树与生成树', path: 'lisan/tree' },
        { title: '组合计数', path: 'lisan/count' },
        { title: '递推关系', path: 'lisan/recurrence' },
        { title: '离散题型地图', path: 'lisan/map' }
      ]},
      { title: '进阶专题', children: [
        { title: '证明方法：归纳、反证与构造', path: 'lisan/proof' },
        { title: '偏序、格与布尔代数', path: 'lisan/lattice' },
        { title: '图的矩阵、连通性与最短路', path: 'lisan/graph-advanced' },
        { title: '二分图匹配与网络流', path: 'lisan/network' },
        { title: '生成函数与递推求解', path: 'lisan/generating' },
        { title: '有限自动机与正则语言', path: 'lisan/automata' }
      ]}
    ]
  },
  {
    id: 'gailv', title: '概率论', desc: '从随机事件与古典概型出发，走向多维分布、条件期望与随机过程',
    children: [
      { title: '入门衔接', children: [
        { title: '概率论在学什么：从频率到概率', path: 'gailv/bridge' },
        { title: '随机事件与概率', path: 'gailv/event' },
        { title: '条件概率与独立性', path: 'gailv/conditional' }
      ]},
      { title: '随机变量', children: [
        { title: '随机变量与分布函数', path: 'gailv/rv' },
        { title: '常见离散分布', path: 'gailv/discrete-dist' },
        { title: '常见连续分布', path: 'gailv/continuous-dist' },
        { title: '期望、方差与矩', path: 'gailv/expect' }
      ]},
      { title: '进阶主题', children: [
        { title: '联合分布与边缘分布', path: 'gailv/joint' },
        { title: '大数定律与中心极限定理：直觉版', path: 'gailv/lln' },
        { title: '概率题型地图', path: 'gailv/map' }
      ]},
      { title: '进阶专题', children: [
        { title: '随机变量的变换与多维分布', path: 'gailv/transform' },
        { title: '条件期望', path: 'gailv/conditional-expect' },
        { title: '矩母函数与特征函数', path: 'gailv/mgf' },
        { title: '数理统计入门：估计与检验', path: 'gailv/inference' },
        { title: '随机过程入门：马尔可夫链', path: 'gailv/markov' },
        { title: '蒙特卡洛与随机模拟', path: 'gailv/monte-carlo' }
      ]}
    ]
  },
  {
    id: 'applied', title: '数学与实作', desc: '把四科接回真实问题：建模、数值计算、工具验算、写作表达与复习方法',
    children: [
      { title: '建模与计算', children: [
        { title: '数学建模：从问题到方程', path: 'applied/modeling' },
        { title: '数值方法：牛顿法与数值积分', path: 'applied/numeric' },
        { title: '用 Python 验算数学', path: 'applied/compute' }
      ]},
      { title: '表达与复习', children: [
        { title: '数学写作与符号规范', path: 'applied/writing' },
        { title: '期末复习：把笔记收成一张图', path: 'applied/exam' }
      ]}
    ]
  },
  {
    id: 'ai', title: '数学在 AI 的应用', desc: '把四科接回模型内部：向量表示、梯度训练、概率损失、注意力与采样、评估与读论文',
    children: [
      { title: '起点与表示', children: [
        { title: '数学在 AI 里到底用在哪', path: 'ai/bridge' },
        { title: '向量与相似度：模型眼里的「意思」', path: 'ai/vector' }
      ]},
      { title: '训练与损失', children: [
        { title: '梯度下降与反向传播', path: 'ai/gradient' },
        { title: '概率视角：极大似然、交叉熵与 KL', path: 'ai/probability' }
      ]},
      { title: '结构与生成', children: [
        { title: '注意力机制里的数学', path: 'ai/attention' },
        { title: '采样与生成：从分布到具体输出', path: 'ai/sampling' }
      ]},
      { title: '评估与阅读', children: [
        { title: '泛化与评估：模型到底好不好', path: 'ai/eval' },
        { title: 'AI 数学地图：怎么读一篇论文', path: 'ai/map' }
      ]}
    ]
  }
];
