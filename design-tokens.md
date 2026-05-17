# AI智能旅游平台 - 设计令牌文档
## Design System Tokens for AI Travel Platform

> **设计系统基础**: Airbnb Design System (定制化)  
> **调性定位**: 智行美学 (Soft Warm 45% + Modern Minimal 35% + Editorial Monocle 15% + Tech Utility 5%)  
> **生成时间**: 2025  
> **适用范围**: 营销落地页、智能输入页、AI方案生成页、方案详情页

---

## 1. Visual Theme | 视觉主题

### 设计哲学
**"温暖启程，智能相伴"**  
融合 Airbnb 的人文温度与 AI 的智能高效，创造一个让人感到被理解、被关怀的旅行规划体验。设计语言应当像一位贴心的旅行顾问——专业而不失温度，智能而不失人性化。

### 核心视觉方向
- **Soft Warm (45%)**: 温暖的色彩、圆润的边角、人性化的插画与图标
- **Modern Minimal (35%)**: 克制的排版、留白呼吸感、聚焦内容的布局
- **Editorial Monocle (15%)**: 精致的排版细节、高品质的图文呈现
- **Tech Utility (5%)**: 智能标识、加载动效、数据可视化

---

## 2. Color Palette | 色彩系统

### 2.1 品牌色系 (Brand Colors)

```css
:root {
  /* 主品牌色 - 温暖天际蓝 */
  --color-brand-primary: #3D8BFF;        /* 天际蓝 - 信任、开阔、启程 */
  --color-brand-primary-light: #6BA5FF;  /* 浅天际蓝 */
  --color-brand-primary-dark: #2B6FD9;   /* 深天际蓝 */
  
  /* 辅助品牌色 - 日落橙 */
  --color-brand-secondary: #FF8C42;      /* 日落橙 - 温暖、活力、记忆点 */
  --color-brand-secondary-light: #FFB07A; /* 浅日落橙 */
  --color-brand-secondary-dark: #E06A2A;  /* 深日落橙 */
  
  /* 点睛色 - 智行紫 */
  --color-brand-accent: #7C5CFC;         /* 智行紫 - AI智能、未来感 */
  --color-brand-accent-light: #A78BFA;   /* 浅智行紫 */
  --color-brand-accent-dark: #6340E0;    /* 深智行紫 */
}
```

### 2.2 中性色系 (Neutral Colors)

```css
:root {
  /* 背景色 */
  --color-bg-primary: #FFFFFF;           /* 主背景 - 纯白 */
  --color-bg-secondary: #F7F5F3;         /* 次背景 - 温暖米白 */
  --color-bg-tertiary: #EEEAE6;          /* 第三背景 - 温暖浅灰 */
  
  /* 文本色 */
  --color-text-primary: #1A1A2E;         /* 主文本 - 深邃蓝黑 */
  --color-text-secondary: #5C5A72;       /* 次文本 - 中灰 */
  --color-text-tertiary: #9D9BAF;        /* 辅助文本 - 浅灰 */
  --color-text-inverse: #FFFFFF;         /* 反色文本 */
  
  /* 边框与分割线 */
  --color-border-light: #E8E5E1;         /* 浅边框 */
  --color-border-medium: #D4D0CB;        /* 中边框 */
  --color-divider: #E8E5E1;              /* 分割线 */
}
```

### 2.3 语义色系 (Semantic Colors)

```css
:root {
  /* 功能语义色 */
  --color-success: #00C781;              /* 成功绿 - 确认、完成 */
  --color-success-light: #E6F9F1;       /* 成功绿浅底 */
  --color-warning: #FFB020;              /* 警告橙 - 提示、注意 */
  --color-warning-light: #FFF8E6;        /* 警告橙浅底 */
  --color-error: #FF6B6B;               /* 错误红 - 警告、删除 */
  --color-error-light: #FFE8E8;         /* 错误红浅底 */
  --color-info: #3D8BFF;                /* 信息蓝 - 提示、引导 */
  --color-info-light: #E8F1FF;          /* 信息蓝浅底 */
}
```

### 2.4 渐变方案 (Gradients)

```css
:root {
  /* 品牌渐变 */
  --gradient-brand-primary: linear-gradient(135deg, #3D8BFF 0%, #7C5CFC 100%);
  --gradient-brand-warm: linear-gradient(135deg, #FF8C42 0%, #FF6B9D 100%);
  --gradient-brand-sunset: linear-gradient(180deg, #FF8C42 0%, #FFB020 100%);
  
  /* 背景渐变 */
  --gradient-bg-hero: linear-gradient(180deg, #FFFFFF 0%, #F7F5F3 100%);
  --gradient-bg-card-hover: linear-gradient(135deg, #FFFFFF 0%, #F7F5F3 100%);
  
  /* AI生成动效渐变 */
  --gradient-ai-thinking: linear-gradient(270deg, #3D8BFF, #7C5CFC, #3D8BFF);
  --gradient-ai-progress: linear-gradient(90deg, #3D8BFF 0%, #7C5CFC 50%, #FF8C42 100%);
}
```

### 2.5 深色模式色彩 (Dark Mode Colors)

```css
[data-theme="dark"] {
  /* 背景色 */
  --color-bg-primary: #1A1A2E;          /* 深蓝黑背景 */
  --color-bg-secondary: #23233A;        /* 次背景 */
  --color-bg-tertiary: #2D2D48;         /* 第三背景 */
  
  /* 文本色 */
  --color-text-primary: #F7F5F3;        /* 主文本 */
  --color-text-secondary: #B8B5C0;      /* 次文本 */
  --color-text-tertiary: #6F6D80;       /* 辅助文本 */
  
  /* 品牌色调整 - 提高亮度以适配深色背景 */
  --color-brand-primary: #6BA5FF;       /* 调亮天际蓝 */
  --color-brand-secondary: #FFB07A;     /* 调亮日落橙 */
  --color-brand-accent: #A78BFA;        /* 调亮智行紫 */
  
  /* 边框 */
  --color-border-light: #3A3A55;        /* 深边框 */
  --color-divider: #3A3A55;             /* 分割线 */
}
```

### 2.6 色彩使用规范

**主色使用场景**:
- CTA按钮、链接、图标激活态
- AI方案生成进度条
- 导航栏活跃状态

**辅助色使用场景**:
- 个性化标签、特色推荐标识
- 促销活动、限时优惠
- 插画点缀色

**点睛色使用场景**:
- AI智能标识、芯片组件
- 加载动效、思考状态
- 高级功能入口

---

## 3. Typography | 排版系统

### 3.1 字体族 (Font Family)

```css
:root {
  /* 中文字体栈 */
  --font-family-zh: 
    "PingFang SC",                      /* 苹方 - 主要中文 */
    "Microsoft YaHei",                  /* 微软雅黑 - Windows fallback */
    "Noto Sans CJK SC",                /* 思源黑体 - 开源方案 */
    sans-serif;                         /* 通用 fallback */
  
  /* 西文字体栈 */
  --font-family-en:
    "Inter",                            /* Inter - 现代感、易读性 */
    "SF Pro Display",                   /* SF Pro - Apple 生态 */
    "Segoe UI",                        /* Segoe - Windows */
    system-ui,                          /* 系统字体 */
    sans-serif;
  
  /* 等宽字体 - 用于数据展示 */
  --font-family-mono:
    "JetBrains Mono",
    "SF Mono",
    "Fira Code",
    "Consolas",
    monospace;
  
  /* 字体组合 */
  --font-family-base: var(--font-family-zh), var(--font-family-en);
  --font-family-heading: var(--font-family-zh), var(--font-family-en);
}
```

### 3.2 字号层级 (Type Scale)

基于 1.25 比例模块 (Major Third Scale)

```css
:root {
  /* 标题字号 */
  --text-hero: 3.052rem;               /* 48.83px - Hero标题 */
  --text-h1: 2.441rem;                 /* 39.06px - 页面主标题 */
  --text-h2: 1.953rem;                 /* 31.25px - 区块标题 */
  --text-h3: 1.563rem;                 /* 25.00px - 卡片标题 */
  --text-h4: 1.25rem;                  /* 20.00px - 小标题 */
  
  /* 正文字号 */
  --text-body-lg: 1.125rem;            /* 18.00px - 大正文 */
  --text-body: 1rem;                   /* 16.00px - 标准正文 */
  --text-body-sm: 0.875rem;            /* 14.00px - 小正文 */
  --text-caption: 0.75rem;             /* 12.00px - 说明文字 */
  
  /* 特殊字号 */
  --text-tag: 0.75rem;                 /* 12.00px - 标签 */
  --text-button: 1rem;                 /* 16.00px - 按钮文字 */
  --text-micro: 0.688rem;              /* 11.00px - 极小文字 */
}
```

### 3.3 行高规范 (Line Height)

```css
:root {
  --line-height-tight: 1.2;            /* 标题、按钮 */
  --line-height-snug: 1.375;           /* 小标题、强调文字 */
  --line-height-normal: 1.5;           /* 正文标准 */
  --line-height-relaxed: 1.625;        /* 长文本阅读 */
  --line-height-loose: 2;              /* 特殊排版 */
}
```

### 3.4 字重规范 (Font Weight)

```css
:root {
  --font-weight-regular: 400;           /* 正文 */
  --font-weight-medium: 500;            /* 次要标题、按钮 */
  --font-weight-semibold: 600;         /* 标题、强调 */
  --font-weight-bold: 700;             /* Hero标题、核心信息 */
}
```

### 3.5 排版应用示例

```css
/* Hero标题 */
.text-hero {
  font-family: var(--font-family-heading);
  font-size: var(--text-hero);
  font-weight: var(--font-weight-bold);
  line-height: var(--line-height-tight);
  letter-spacing: -0.02em;
}

/* 页面主标题 */
.text-h1 {
  font-family: var(--font-family-heading);
  font-size: var(--text-h1);
  font-weight: var(--font-weight-bold);
  line-height: var(--line-height-tight);
  letter-spacing: -0.01em;
}

/* 标准正文 */
.text-body {
  font-family: var(--font-family-base);
  font-size: var(--text-body);
  font-weight: var(--font-weight-regular);
  line-height: var(--line-height-normal);
}

/* 按钮文字 */
.text-button {
  font-family: var(--font-family-base);
  font-size: var(--text-button);
  font-weight: var(--font-weight-medium);
  line-height: var(--line-height-tight);
  letter-spacing: 0.01em;
}
```

---

## 4. Component Styles | 组件样式

### 4.1 按钮系统 (Buttons)

```css
:root {
  /* 按钮尺寸 */
  --button-height-lg: 56px;             /* 大按钮 - Hero、关键操作 */
  --button-height-md: 48px;             /* 标准按钮 */
  --button-height-sm: 40px;             /* 小按钮 - 次要操作 */
  --button-height-xs: 32px;             /* 极小按钮 - 标签式操作 */
  
  /* 按钮圆角 - Soft Warm 调性 */
  --button-radius-lg: 16px;             /* 大按钮圆角 */
  --button-radius-md: 12px;             /* 标准圆角 */
  --button-radius-sm: 8px;              /* 小圆角 */
  --button-radius-full: 9999px;         /* 胶囊按钮 */
  
  /* 按钮内边距 */
  --button-padding-x-lg: 32px;
  --button-padding-x-md: 24px;
  --button-padding-x-sm: 16px;
}
```

#### 按钮类型

**主按钮 (Primary Button)**
```css
.btn-primary {
  background: var(--gradient-brand-primary);
  color: var(--color-text-inverse);
  height: var(--button-height-md);
  border-radius: var(--button-radius-md);
  padding: 0 var(--button-padding-x-md);
  font-weight: var(--font-weight-medium);
  box-shadow: 0 2px 8px rgba(61, 139, 255, 0.3);
  transition: all 0.2s ease;
}

.btn-primary:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(61, 139, 255, 0.4);
}

.btn-primary:active {
  transform: translateY(0);
  box-shadow: 0 1px 4px rgba(61, 139, 255, 0.3);
}
```

**次按钮 (Secondary Button)**
```css
.btn-secondary {
  background: var(--color-bg-primary);
  color: var(--color-brand-primary);
  border: 2px solid var(--color-brand-primary);
  height: var(--button-height-md);
  border-radius: var(--button-radius-md);
}
```

**幽灵按钮 (Ghost Button)**
```css
.btn-ghost {
  background: transparent;
  color: var(--color-text-primary);
  height: var(--button-height-md);
  border-radius: var(--button-radius-md);
}

.btn-ghost:hover {
  background: var(--color-bg-secondary);
}
```

**AI按钮 (AI Button)** - 特殊组件
```css
.btn-ai {
  background: var(--gradient-brand-primary);
  color: var(--color-text-inverse);
  height: var(--button-height-lg);
  border-radius: var(--button-radius-full);  /* 胶囊形 - 友好感 */
  padding: 0 var(--button-padding-x-lg);
  font-weight: var(--font-weight-medium);
  position: relative;
  overflow: hidden;
}

/* AI思考动效 */
.btn-ai::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 200%;
  height: 100%;
  background: var(--gradient-ai-thinking);
  animation: ai-thinking 2s linear infinite;
  opacity: 0.3;
}

@keyframes ai-thinking {
  0% { left: -100%; }
  100% { left: 100%; }
}
```

### 4.2 卡片系统 (Cards)

```css
:root {
  /* 卡片圆角 - Soft Warm 调性 */
  --card-radius: 20px;                 /* 大圆角 - 温暖感 */
  --card-radius-sm: 16px;              /* 小圆角 */
  
  /* 卡片阴影 - 柔和层次 */
  --card-shadow-sm: 0 2px 8px rgba(26, 26, 46, 0.06);
  --card-shadow-md: 0 4px 16px rgba(26, 26, 46, 0.08);
  --card-shadow-lg: 0 8px 32px rgba(26, 26, 46, 0.12);
  --card-shadow-hover: 0 12px 40px rgba(26, 26, 46, 0.16);
  
  /* 卡片内边距 */
  --card-padding: 24px;
  --card-padding-sm: 16px;
}
```

#### 方案卡片 (Trip Card) - 核心组件
```css
.trip-card {
  background: var(--color-bg-primary);
  border-radius: var(--card-radius);
  box-shadow: var(--card-shadow-md);
  padding: var(--card-padding);
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  cursor: pointer;
  position: relative;
  overflow: hidden;
}

.trip-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--card-shadow-hover);
}

/* 卡片封面图 */
.trip-card__cover {
  width: 100%;
  height: 240px;
  border-radius: var(--card-radius-sm);
  object-fit: cover;
  margin-bottom: 16px;
}

/* 个性标签 */
.trip-card__tag {
  display: inline-flex;
  align-items: center;
  padding: 4px 12px;
  border-radius: var(--button-radius-full);
  background: var(--color-brand-accent-light);
  color: var(--color-brand-accent-dark);
  font-size: var(--text-tag);
  font-weight: var(--font-weight-medium);
  position: absolute;
  top: 16px;
  left: 16px;
}

/* 数据来源标注 */
.trip-card__source {
  display: flex;
  align-items: center;
  gap: 4px;
  font-size: var(--text-caption);
  color: var(--color-text-tertiary);
  margin-top: 12px;
}

.trip-card__source-icon {
  width: 14px;
  height: 14px;
  opacity: 0.6;
}
```

### 4.3 输入框系统 (Inputs)

```css
:root {
  /* 输入框高度 - 与按钮保持一致 */
  --input-height-lg: 56px;
  --input-height-md: 48px;
  --input-height-sm: 40px;
  
  /* 输入框圆角 */
  --input-radius: 12px;                /* 温暖圆角 */
  
  /* 输入框边框 */
  --input-border: 2px solid var(--color-border-light);
  --input-border-focus: 2px solid var(--color-brand-primary);
  --input-border-error: 2px solid var(--color-error);
  
  /* 输入框内边距 */
  --input-padding-x: 16px;
  --input-padding-y: 12px;
}
```

#### 文本输入框
```css
.input-text {
  width: 100%;
  height: var(--input-height-md);
  padding: 0 var(--input-padding-x);
  border: var(--input-border);
  border-radius: var(--input-radius);
  font-size: var(--text-body);
  color: var(--color-text-primary);
  background: var(--color-bg-primary);
  transition: all 0.2s ease;
}

.input-text:focus {
  outline: none;
  border: var(--input-border-focus);
  box-shadow: 0 0 0 4px rgba(61, 139, 255, 0.1);
}

.input-text::placeholder {
  color: var(--color-text-tertiary);
}
```

#### 智能输入框 (Smart Input) - 核心组件
```css
.smart-input {
  position: relative;
  width: 100%;
  max-width: 680px;
  margin: 0 auto;
}

/* 渐进式输入 - 分步展示 */
.smart-input__step {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: var(--input-padding-y) var(--input-padding-x);
  background: var(--color-bg-primary);
  border: var(--input-border);
  border-radius: var(--input-radius);
  min-height: var(--input-height-lg);
  transition: all 0.3s ease;
}

.smart-input__step.active {
  border: var(--input-border-focus);
  box-shadow: 0 0 0 4px rgba(61, 139, 255, 0.1);
}

/* 输入标签 - 极简提示 */
.smart-input__label {
  font-size: var(--text-body-sm);
  color: var(--color-text-tertiary);
  white-space: nowrap;
}

/* 输入值 - 已输入内容 */
.smart-input__value {
  font-size: var(--text-body);
  color: var(--color-text-primary);
  font-weight: var(--font-weight-medium);
}

/* AI建议芯片 */
.smart-input__suggestion {
  display: inline-flex;
  align-items: center;
  padding: 6px 16px;
  background: var(--color-bg-secondary);
  border-radius: var(--button-radius-full);
  font-size: var(--text-body-sm);
  color: var(--color-brand-primary);
  cursor: pointer;
  transition: all 0.2s ease;
}

.smart-input__suggestion:hover {
  background: var(--color-info-light);
}
```

### 4.4 标签系统 (Tags & Chips)

```css
:root {
  /* 标签圆角 */
  --tag-radius: 9999px;                /* 胶囊形 */
  
  /* 标签内边距 */
  --tag-padding-x: 16px;
  --tag-padding-y: 6px;
}
```

#### 个性标签 (Personality Tag)
```css
.tag-personality {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: var(--tag-padding-y) var(--tag-padding-x);
  border-radius: var(--tag-radius);
  font-size: var(--text-tag);
  font-weight: var(--font-weight-medium);
  transition: all 0.2s ease;
}

/* 标签类型 - 对应不同个性 */
.tag-personality.explorer {
  background: linear-gradient(135deg, #3D8BFF, #6BA5FF);
  color: white;
}

.tag-personality.family {
  background: linear-gradient(135deg, #FF8C42, #FFB07A);
  color: white;
}

.tag-personality.business {
  background: linear-gradient(135deg, #7C5CFC, #A78BFA);
  color: white;
}

.tag-personality.foodie {
  background: linear-gradient(135deg, #FF6B9D, #FF8CB5);
  color: white;
}
```

#### AI芯片 (AI Chip)
```css
.chip-ai {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 20px;
  background: var(--gradient-brand-primary);
  border-radius: var(--tag-radius);
  color: var(--color-text-inverse);
  font-size: var(--text-body-sm);
  font-weight: var(--font-weight-medium);
  box-shadow: 0 2px 8px rgba(61, 139, 255, 0.3);
}

/* AI图标动效 */
.chip-ai__icon {
  width: 16px;
  height: 16px;
  animation: ai-pulse 2s ease-in-out infinite;
}

@keyframes ai-pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}
```

### 4.5 导航系统 (Navigation)

#### 顶部导航栏
```css
.navbar {
  position: sticky;
  top: 0;
  z-index: 100;
  height: 72px;
  padding: 0 32px;
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--color-border-light);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

/* 品牌标识 */
.navbar__logo {
  font-size: var(--text-h3);
  font-weight: var(--font-weight-bold);
  color: var(--color-brand-primary);
  text-decoration: none;
}

/* 导航链接 */
.navbar__link {
  font-size: var(--text-body);
  color: var(--color-text-secondary);
  text-decoration: none;
  padding: 8px 16px;
  border-radius: var(--button-radius-sm);
  transition: all 0.2s ease;
}

.navbar__link:hover {
  color: var(--color-brand-primary);
  background: var(--color-info-light);
}

.navbar__link.active {
  color: var(--color-brand-primary);
  font-weight: var(--font-weight-medium);
}
```

---

## 5. Layout | 布局系统

### 5.1 栅格系统 (Grid System)

```css
:root {
  /* 栅格配置 */
  --grid-columns: 12;                  /* 12列栅格 */
  --grid-gutter: 24px;                 /* 间距 */
  --grid-margin: 32px;                 /* 页边距 */
  
  /* 容器宽度 */
  --container-sm: 640px;              /* 小屏容器 */
  --container-md: 768px;              /* 中屏容器 */
  --container-lg: 1024px;             /* 大屏容器 */
  --container-xl: 1280px;             /* 超大屏容器 */
  --container-2xl: 1440px;            /* 2K屏容器 */
}
```

#### 容器类
```css
.container {
  width: 100%;
  margin: 0 auto;
  padding: 0 var(--grid-margin);
}

@media (min-width: 640px) {
  .container { max-width: var(--container-sm); }
}

@media (min-width: 768px) {
  .container { max-width: var(--container-md); }
}

@media (min-width: 1024px) {
  .container { max-width: var(--container-lg); }
}

@media (min-width: 1280px) {
  .container { max-width: var(--container-xl); }
}

@media (min-width: 1440px) {
  .container { max-width: var(--container-2xl); }
}
```

### 5.2 间距系统 (Spacing Scale)

基于 4px 基础单位的间距层级

```css
:root {
  /* 基础间距 */
  --space-1: 4px;                     /* 最小间距 */
  --space-2: 8px;                     /* 紧凑间距 */
  --space-3: 12px;                    /* 小间距 */
  --space-4: 16px;                    /* 标准间距 */
  --space-5: 20px;                    /* 中等间距 */
  --space-6: 24px;                    /* 大间距 */
  --space-8: 32px;                    /* 超大间距 */
  --space-10: 40px;                   /* 段落间距 */
  --space-12: 48px;                   /* 区块间距 */
  --space-16: 64px;                   /* 大区块间距 */
  --space-20: 80px;                   /* 页面间距 */
  --space-24: 96px;                   /* Hero间距 */
  
  /* 组件内间距 */
  --inset-xs: var(--space-2);
  --inset-sm: var(--space-3);
  --inset-md: var(--space-4);
  --inset-lg: var(--space-6);
  --inset-xl: var(--space-8);
}
```

### 5.3 布局模板

#### 营销落地页布局
```css
.layout-landing {
  display: flex;
  flex-direction: column;
  gap: var(--space-20);
  padding: var(--space-20) 0;
}

.layout-landing__hero {
  text-align: center;
  max-width: 800px;
  margin: 0 auto;
}

.layout-landing__features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: var(--space-8);
}
```

#### 智能输入页布局
```css
.layout-input {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: calc(100vh - 72px);  /* 减去导航栏高度 */
  padding: var(--space-8);
  gap: var(--space-8);
}
```

#### AI方案生成页布局
```css
.layout-generating {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: calc(100vh - 72px);
  gap: var(--space-8);
  text-align: center;
}

/* AI思考动效容器 */
.layout-generating__animation {
  width: 200px;
  height: 200px;
  position: relative;
}
```

#### 方案详情页布局
```css
.layout-detail {
  display: grid;
  grid-template-columns: 1fr 380px;  /* 主内容 + 侧边栏 */
  gap: var(--space-8);
  padding: var(--space-8) 0;
}

@media (max-width: 1024px) {
  .layout-detail {
    grid-template-columns: 1fr;  /* 移动端单列 */
  }
}

.layout-detail__sidebar {
  position: sticky;
  top: 96px;  /* 导航栏高度 + 间距 */
  height: fit-content;
}
```

---

## 6. Depth & Elevation | 深度与层级

### 6.1 阴影系统 (Shadow System)

```css
:root {
  /* 阴影层级 - 柔和层次感 */
  --shadow-xs: 0 1px 2px rgba(26, 26, 46, 0.04);
  --shadow-sm: 0 2px 8px rgba(26, 26, 46, 0.06);
  --shadow-md: 0 4px 16px rgba(26, 26, 46, 0.08);
  --shadow-lg: 0 8px 32px rgba(26, 26, 46, 0.12);
  --shadow-xl: 0 12px 48px rgba(26, 26, 46, 0.16);
  --shadow-2xl: 0 20px 64px rgba(26, 26, 46, 0.20);
  
  /* 彩色阴影 - 品牌色 */
  --shadow-brand: 0 4px 16px rgba(61, 139, 255, 0.2);
  --shadow-brand-lg: 0 8px 32px rgba(61, 139, 255, 0.3);
  
  /* 内阴影 - 凹陷效果 */
  --shadow-inner: inset 0 2px 4px rgba(26, 26, 46, 0.06);
}
```

### 6.2 Z-Index 层级

```css
:root {
  /* Z-Index 层级管理 */
  --z-behind: -1;
  --z-default: 0;
  --z-dropdown: 100;
  --z-sticky: 200;
  --z-overlay: 300;
  --z-modal: 400;
  --z-toast: 500;
  --z-tooltip: 600;
}
```

---

## 7. Cautions | 设计禁区

### ❌ 避免的设计反模式

1. **过度使用渐变**  
   - 渐变仅用于品牌强调、AI动效、特殊按钮  
   - 不要在背景、大范围区域使用渐变，保持界面清爽

2. **圆角不一致**  
   - 按钮、卡片、输入框必须遵循统一的圆角规范  
   - 标题卡片用 20px，小组件用 12px，不要随意取值

3. **色彩过载**  
   - 每屏主色（天际蓝）使用不超过 3 处  
   - 辅助色（日落橙）仅用于 1-2 处强调点  
   - 点睛色（智行紫）仅用于 AI 相关元素

4. **间距混乱**  
   - 严格使用 4px 基础单位的间距层级  
   - 避免随意的像素值（如 13px、27px）

5. **动效过度**  
   - AI生成动效时长不超过 3 秒  
   - 页面过渡动效使用 0.3s 标准时长  
   - 避免在输入页使用分散注意力的动效

6. **卡片信息过载**  
   - 方案卡片最多展示 3 个核心信息点  
   - 避免卡片内文字超过 3 行

---

## 8. Responsive Behavior | 响应式行为

### 8.1 断点系统 (Breakpoints)

```css
:root {
  /* 断点定义 */
  --breakpoint-sm: 640px;              /* 手机横屏 */
  --breakpoint-md: 768px;              /* 平板 */
  --breakpoint-lg: 1024px;             /* 小笔记本 */
  --breakpoint-xl: 1280px;             /* 大笔记本/台式机 */
  --breakpoint-2xl: 1440px;            /* 大屏 */
}
```

### 8.2 响应式策略

#### 移动端适配 (Mobile First)
```css
/* 基础样式 - 移动端 */
.smart-input__step {
  flex-direction: column;
  align-items: flex-start;
  gap: var(--space-2);
}

.trip-card {
  padding: var(--card-padding-sm);
}

/* 平板及以上 */
@media (min-width: 768px) {
  .smart-input__step {
    flex-direction: row;
    align-items: center;
    gap: var(--space-4);
  }
  
  .trip-card {
    padding: var(--card-padding);
  }
}
```

#### 响应式排版
```css
/* 移动端 Hero 标题缩小 */
.text-hero {
  font-size: var(--text-h1);  /* 39px */
}

@media (min-width: 768px) {
  .text-hero {
    font-size: var(--text-hero);  /* 48px */
  }
}
```

### 8.3 移动端特化

**底部导航栏 (Mobile Bottom Nav)**
```css
@media (max-width: 768px) {
  .navbar {
    display: none;  /* 移动端隐藏顶部导航 */
  }
  
  .navbar-mobile {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    height: 64px;
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(12px);
    border-top: 1px solid var(--color-border-light);
    display: flex;
    justify-content: space-around;
    align-items: center;
    z-index: var(--z-sticky);
  }
  
  /* 为底部导航腾出空间 */
  body {
    padding-bottom: 64px;
  }
}
```

---

## 9. Animation & Motion | 动效规范

### 9.1 动效原则

**"轻盈流畅，智能感知"**  
- 动效时长：标准 0.3s，快速 0.15s，慢速 0.5s  
- 缓动函数：cubic-bezier(0.4, 0, 0.2, 1) - Material Design 标准  
- AI 动效：使用渐变流动、脉冲、进度条等形式

### 9.2 AI生成动效 (AI Generation Animation)

#### 思考状态 (Thinking State)
```css
@keyframes ai-thinking-pulse {
  0%, 100% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.1);
    opacity: 0.7;
  }
}

.ai-thinking {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  background: var(--gradient-ai-thinking);
  animation: ai-thinking-pulse 2s ease-in-out infinite;
  position: relative;
}

/* 思考光环 */
.ai-thinking::after {
  content: '';
  position: absolute;
  inset: -20px;
  border-radius: 50%;
  border: 2px solid var(--color-brand-primary);
  opacity: 0.3;
  animation: ai-ring 2s ease-in-out infinite;
}

@keyframes ai-ring {
  0%, 100% { transform: scale(1); opacity: 0.3; }
  50% { transform: scale(1.2); opacity: 0; }
}
```

#### 进度条 (Progress Bar)
```css
.ai-progress {
  width: 100%;
  max-width: 400px;
  height: 8px;
  background: var(--color-bg-tertiary);
  border-radius: 9999px;
  overflow: hidden;
  position: relative;
}

.ai-progress__bar {
  height: 100%;
  width: 0%;
  background: var(--gradient-ai-progress);
  border-radius: 9999px;
  animation: ai-progress-fill 3s ease-in-out forwards;
}

@keyframes ai-progress-fill {
  0% { width: 0%; }
  50% { width: 60%; }
  100% { width: 100%; }
}
```

#### 方案生成完成动效
```css
@keyframes ai-complete {
  0% {
    transform: scale(0.8);
    opacity: 0;
  }
  50% {
    transform: scale(1.05);
  }
  100% {
    transform: scale(1);
    opacity: 1;
  }
}

.ai-result {
  animation: ai-complete 0.5s cubic-bezier(0.4, 0, 0.2, 1);
}
```

### 9.3 页面过渡动效 (Page Transitions)

```css
/* 页面进入动效 */
@keyframes page-enter {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.page-enter {
  animation: page-enter 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* 页面退出动效 */
@keyframes page-exit {
  from {
    opacity: 1;
    transform: translateY(0);
  }
  to {
    opacity: 0;
    transform: translateY(-20px);
  }
}

.page-exit {
  animation: page-exit 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}
```

### 9.4 微交互 (Micro-interactions)

#### 按钮悬停动效
```css
.btn-primary {
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-brand-lg);
}

.btn-primary:active {
  transform: translateY(0);
  box-shadow: var(--shadow-brand);
}
```

#### 卡片悬停动效
```css
.trip-card {
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.trip-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-xl);
}
```

#### 输入框聚焦动效
```css
.input-text {
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

.input-text:focus {
  transform: translateY(-1px);
  box-shadow: 0 0 0 4px rgba(61, 139, 255, 0.1);
}
```

### 9.5 加载占位动效 (Skeleton Screens)

```css
@keyframes skeleton-shimmer {
  0% {
    background-position: -200% 0;
  }
  100% {
    background-position: 200% 0;
  }
}

.skeleton {
  background: linear-gradient(
    90deg,
    var(--color-bg-tertiary) 25%,
    var(--color-bg-secondary) 50%,
    var(--color-bg-tertiary) 75%
  );
  background-size: 200% 100%;
  animation: skeleton-shimmer 1.5s ease-in-out infinite;
  border-radius: var(--card-radius-sm);
}
```

---

## 10. Dark Mode Adaptation | 深色模式适配

### 10.1 适配策略

**自动 + 手动切换**  
- 默认跟随系统主题 (`prefers-color-scheme`)  
- 提供手动切换按钮  
- 平滑过渡动效 (0.3s)

### 10.2 深色模式样式覆盖

详见 [2.5 深色模式色彩](#25-深色模式色彩-dark-mode-colors)

### 10.3 深色模式专项调整

```css
/* 卡片阴影调整 - 深色模式下使用发光效果 */
[data-theme="dark"] .trip-card {
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
}

[data-theme="dark"] .trip-card:hover {
  box-shadow: 0 8px 32px rgba(107, 165, 255, 0.2);  /* 蓝紫色发光 */
}

/* 图片亮度调整 */
[data-theme="dark"] .trip-card__cover {
  filter: brightness(0.8);
}

/* 渐变调整 - 深色模式下降低对比度 */
[data-theme="dark"] .gradient-brand-primary {
  background: linear-gradient(135deg, #6BA5FF 0%, #A78BFA 100%);
}
```

### 10.4 主题切换动效

```css
/* 全局过渡动效 */
* {
  transition: background-color 0.3s ease,
              color 0.3s ease,
              border-color 0.3s ease,
              box-shadow 0.3s ease;
}
```

---

## 11. Agent Prompt Guide | AI 生成引导

### 11.1 设计令牌使用说明

当使用 AI 生成界面代码时，请遵循以下规范：

**✅ 正确用法**
```css
/* 使用 CSS 变量 */
.my-component {
  background: var(--color-brand-primary);
  padding: var(--space-6);
  border-radius: var(--card-radius);
  box-shadow: var(--shadow-md);
}

/* 组合使用 */
.ai-button {
  background: var(--gradient-brand-primary);
  color: var(--color-text-inverse);
  border-radius: var(--button-radius-full);
}
```

**❌ 错误用法**
```css
/* 不要硬编码色值 */
.my-component {
  background: #3D8BFF;  /* 错误！ */
  padding: 23px;        /* 错误！不符合间距层级 */
}

/* 不要随意创造新色值 */
.weird-color {
  color: #有些奇怪的颜色;  /* 错误！ */
}
```

### 11.2 组件生成提示词模板

**生成方案卡片**
```
请生成一个旅游方案卡片组件，要求：
- 使用设计令牌中的 --card-radius (20px) 圆角
- 阴影使用 --shadow-md，悬停时提升到 --shadow-xl
- 标签使用 .tag-personality 系列样式
- 数据来源标注使用 .trip-card__source 样式
- 卡片悬停时向上移动 4px 并放大阴影
```

**生成智能输入框**
```
请生成一个渐进式智能输入框，要求：
- 使用 .smart-input 容器类
- 每一步使用 .smart-input__step 样式
- 输入标签使用 --text-body-sm 和 --color-text-tertiary
- 输入值使用 --text-body 和 --font-weight-medium
- AI建议芯片使用 .smart-input__suggestion 样式
- 聚焦状态使用 --color-brand-primary 边框和阴影
```

**生成AI动效**
```
请生成AI方案生成时的动效，要求：
- 使用 .ai-thinking 思考状态动效
- 进度条使用 .ai-progress 和 .ai-progress__bar
- 完成时使用 .ai-result 进入动效
- 整体时长不超过 3 秒
- 使用 --gradient-ai-progress 渐变
```

### 11.3 设计系统检查清单

在完成设计或代码后，检查以下项目：

- [ ] 所有颜色是否使用了 CSS 变量（禁止硬编码色值）
- [ ] 所有间距是否来自间距层级（4px 基础单位）
- [ ] 圆角是否符合规范（卡片 20px，按钮 12px，标签 9999px）
- [ ] 字体是否使用了排版令牌
- [ ] 动效时长是否符合规范（标准 0.3s）
- [ ] 深色模式是否已测试
- [ ] 移动端响应式是否已适配
- [ ] 交互状态（hover/active/focus）是否已实现

---

## 12. Design Tokens Export | 设计令牌导出

### 12.1 Figma 设计令牌

```json
{
  "colors": {
    "brand-primary": "#3D8BFF",
    "brand-secondary": "#FF8C42",
    "brand-accent": "#7C5CFC",
    "bg-primary": "#FFFFFF",
    "bg-secondary": "#F7F5F3",
    "text-primary": "#1A1A2E"
  },
  "typography": {
    "font-family": "PingFang SC, Microsoft YaHei, Inter, sans-serif",
    "hero": "3.052rem",
    "h1": "2.441rem",
    "body": "1rem"
  },
  "spacing": {
    "4": "4px",
    "8": "8px",
    "16": "16px",
    "24": "24px",
    "32": "32px"
  },
  "border-radius": {
    "card": "20px",
    "button": "12px",
    "tag": "9999px"
  }
}
```

### 12.2 Tailwind CSS 配置

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        brand: {
          primary: '#3D8BFF',
          secondary: '#FF8C42',
          accent: '#7C5CFC',
        },
        bg: {
          primary: '#FFFFFF',
          secondary: '#F7F5F3',
          tertiary: '#EEEAE6',
        },
        text: {
          primary: '#1A1A2E',
          secondary: '#5C5A72',
          tertiary: '#9D9BAF',
        }
      },
      borderRadius: {
        'card': '20px',
        'button': '12px',
      },
      spacing: {
        '18': '4.5rem',
        '88': '22rem',
      },
      fontFamily: {
        'sans': ['PingFang SC', 'Microsoft YaHei', 'Inter', 'sans-serif'],
      },
      boxShadow: {
        'brand': '0 4px 16px rgba(61, 139, 255, 0.2)',
        'brand-lg': '0 8px 32px rgba(61, 139, 255, 0.3)',
      }
    }
  }
}
```

---

## 附录：设计系统使用示例

### 完整页面示例 - 智能输入页

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>AI智能旅游规划 - 输入您的需求</title>
  <style>
    /* 这里引入上述设计令牌 */
    :root {
      /* 复制上述 :root 中的所有 CSS 变量 */
    }
    
    /* 组件样式 */
    /* 复制上述所有组件样式 */
  </style>
</head>
<body>
  <!-- 导航栏 -->
  <nav class="navbar">
    <a href="/" class="navbar__logo">🤖 AI旅行规划师</a>
    <div>
      <a href="/about" class="navbar__link">关于</a>
      <a href="/history" class="navbar__link">历史方案</a>
    </div>
  </nav>

  <!-- 智能输入页 -->
  <main class="layout-input">
    <h1 class="text-h1">说走就走，AI为你规划</h1>
    <p class="text-body-lg" style="color: var(--color-text-secondary);">
      告诉我你的目的地、时间、人数，剩下的交给我
    </p>

    <!-- 智能输入框 -->
    <div class="smart-input">
      <div class="smart-input__step active">
        <span class="smart-input__label">📍 目的地</span>
        <span class="smart-input__value">东京，日本</span>
        <div class="smart-input__suggestion">大阪</div>
        <div class="smart-input__suggestion">京都</div>
      </div>

      <div class="smart-input__step">
        <span class="smart-input__label">📅 出行时间</span>
        <span class="smart-input__value">2025年3月15日 - 3月22日</span>
      </div>

      <div class="smart-input__step">
        <span class="smart-input__label">👥 人数</span>
        <span class="smart-input__value">2人</span>
      </div>
    </div>

    <!-- AI生成按钮 -->
    <button class="btn-ai">
      ✨ AI生成专属方案
    </button>
  </main>
</body>
</html>
```

---

**文档版本**: v1.0  
**最后更新**: 2025  
**维护者**: AI智能旅游平台设计团队  

> 💡 **使用建议**: 将此设计令牌文档作为单一事实来源（Single Source of Truth），确保所有设计产出和代码实现保持一致性。
