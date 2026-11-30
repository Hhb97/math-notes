// 大学数学学习目录：面向高中毕业生，按「衔接 → 核心 → 题型」组织
window.NAV = [
  {
    id: 'gaoshu', title: '高等数学', desc: '从高中函数与极限直觉出发，走向导数、积分、级数与微分方程',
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
      ]}
    ]
  },
  {
    id: 'xiandai', title: '线性代数', desc: '从解方程组出发，理解行列式、矩阵、向量空间与特征值',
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
      ]}
    ]
  },
  {
    id: 'lisan', title: '离散数学', desc: '从逻辑与集合入手，走进关系、图论、计数与递推',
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
      ]}
    ]
  },
  {
    id: 'gailv', title: '概率论', desc: '从随机事件与古典概型出发，走向分布、数字特征与极限定理',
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
      ]}
    ]
  }
];
