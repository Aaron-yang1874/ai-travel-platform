#!/usr/bin/env python3
# fix-prototype-v2.py - 根据质量审查报告修正AI旅游平台原型

import re

# 读取原始文件
with open(r"C:\Users\杭州西路大魔王\Documents\workbuddy\AI_travle\ai-travel-prototype.html", "r", encoding="utf-8") as f:
    content = f.read()

# ========== 1. 在设计令牌 :root 中添加 RGB 变量 ==========
rgb_insert = """
      /* RGB值（用于alpha通道） */
      --color-bg-primary-rgb: 255, 255, 255;
      --color-text-primary-rgb: 26, 26, 46;
      --color-brand-primary-rgb: 61, 139, 255;
"""
content = content.replace("      --color-text-inverse: #FFFFFF;", "      --color-text-inverse: #FFFFFF;" + rgb_insert)

# ========== 2. 修复CSS硬编码 ==========
# 第320行附近：navbar background
content = content.replace(
    "background: rgba(255, 255, 255, 0.9);",
    "background: rgba(var(--color-bg-primary-rgb), 0.9);"
)

# 第997行附近：itinerary-header__info 渐变
content = content.replace(
    "background: linear-gradient(to top, rgba(0,0,0,0.8), transparent);",
    "background: linear-gradient(to top, rgba(var(--color-text-primary-rgb), 0.8), transparent);"
)

# ========== 3. 添加图标CSS基础类 ==========
icon_css = """
      /* 图标基础样式 */
      --icon-xs: 16px;
      --icon-sm: 20px;
      --icon-md: 24px;
      --icon-lg: 32px;
      --icon-xl: 48px;
      
      /* 圆角统一 */
      --radius-full: 9999px;
"""
content = content.replace("      --text-micro: 0.688rem;", "--text-micro: 0.688rem;" + icon_css)

# ========== 4. 修正圆角不一致 ==========
content = content.replace("border-radius: 50%;", "border-radius: var(--radius-full);")

# ========== 5. 添加深色模式缺失样式 ==========
dark_mode_addition = """
      
      /* 深色模式补充样式 */
      --color-bg-primary-rgb-dark: 26, 26, 46;
      """
# 在 [data-theme="dark"] 块中添加样式
dark_additions = """
      
      /* Feature卡片图标背景 */
      [data-theme="dark"] .feature-card__icon {
        background: rgba(var(--color-brand-primary-rgb), 0.15);
      }
      
      /* 用户评价文本 */
      [data-theme="dark"] .testimonial-card__text {
        color: var(--color-text-secondary);
      }
      
      /* AI芯片深色模式 */
      [data-theme="dark"] .chip-ai {
        box-shadow: 0 2px 8px rgba(var(--color-brand-primary-rgb), 0.3);
      }
      
      /* 方案卡片深色模式阴影 */
      [data-theme="dark"] .trip-card {
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
      }
      
      [data-theme="dark"] .trip-card:hover {
        box-shadow: 0 8px 32px rgba(var(--color-brand-primary-rgb), 0.2);
      }
      
      /* 图片亮度调整 */
      [data-theme="dark"] .trip-card__cover,
      [data-theme="dark"] .itinerary-header__cover {
        filter: brightness(0.8);
      }
"""

# 找到 </style> 前的 [data-theme="dark"] 块并添加
theme_dark_end = content.find("  </style>")
if theme_dark_end > 0:
    insert_pos = theme_dark_end
    content = content[:insert_pos] + dark_additions + "\n" + content[insert_pos:]

# ========== 6. 替换导航栏 Emoji Logo ==========
old_logo = """        <a href="#" class="navbar__logo">
          <span>🤖</span>
          <span>AI旅行规划师</span>
        </a>"""
new_logo = """        <a href="#" class="navbar__logo">
          <svg class="logo-icon" viewBox="0 0 24 24" width="28" height="28" style="margin-right:8px;">
            <defs>
              <linearGradient id="logoGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#3D8BFF;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#7C5CFC;stop-opacity:1" />
              </linearGradient>
            </defs>
            <path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5" stroke="url(#logoGrad)" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="12" cy="12" r="3" fill="url(#logoGrad)"/>
          </svg>
          <span>AI旅行规划师</span>
        </a>"""
content = content.replace(old_logo, new_logo)

# ========== 7. 替换输入页 Emoji 图标 ==========
# 📍 目的地
content = content.replace(
    '<span class="smart-input__label">📍 目的地</span>',
    '''<span class="smart-input__label">
            <svg class="icon" viewBox="0 0 24 24" width="18" height="18" style="margin-right:6px;vertical-align:middle;">
              <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z" fill="currentColor"/>
            </svg>
            目的地</span>'''
)

# 📅 出行时间
content = content.replace(
    '<span class="smart-input__label">📅 出行时间</span>',
    '''<span class="smart-input__label">
            <svg class="icon" viewBox="0 0 24 24" width="18" height="18" style="margin-right:6px;vertical-align:middle;">
              <rect x="3" y="4" width="18" height="18" rx="2" ry="2" fill="none" stroke="currentColor" stroke-width="1.5"/>
              <line x1="16" y1="2" x2="16" y2="6" stroke="currentColor" stroke-width="1.5"/>
              <line x1="8" y1="2" x2="8" y2="6" stroke="currentColor" stroke-width="1.5"/>
              <line x1="3" y1="10" x2="21" y2="10" stroke="currentColor" stroke-width="1.5"/>
            </svg>
            出行时间</span>'''
)

# 👥 人数
content = content.replace(
    '<span class="smart-input__label">👥 人数</span>',
    '''<span class="smart-input__label">
            <svg class="icon" viewBox="0 0 24 24" width="18" height="18" style="margin-right:6px;vertical-align:middle;">
              <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2" fill="none" stroke="currentColor" stroke-width="1.5"/>
              <circle cx="9" cy="7" r="4" fill="none" stroke="currentColor" stroke-width="1.5"/>
              <path d="M23 21v-2a4 4 0 0 0-3-3.87" fill="none" stroke="currentColor" stroke-width="1.5"/>
              <path d="M16 3.13a4 4 0 0 1 0 7.75" fill="none" stroke="currentColor" stroke-width="1.5"/>
            </svg>
            人数</span>'''
)

# 💰 预算
content = content.replace(
    '<span class="smart-input__label">💰 预算/人</span>',
    '''<span class="smart-input__label">
            <svg class="icon" viewBox="0 0 24 24" width="18" height="18" style="margin-right:6px;vertical-align:middle;">
              <line x1="12" y1="1" x2="12" y2="23" stroke="currentColor" stroke-width="1.5"/>
              <path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6" fill="none" stroke="currentColor" stroke-width="1.5"/>
            </svg>
            预算/人</span>'''
)

# ========== 8. 替换方案卡片元信息 Emoji ==========
# 📅 日期
content = content.replace(
    '<span>📅 3月15日 - 3月22日</span>',
    '''<span>
              <svg class="icon" viewBox="0 0 24 24" width="14" height="14" style="margin-right:4px;vertical-align:middle;">
                <rect x="3" y="4" width="18" height="18" rx="2" ry="2" fill="none" stroke="currentColor" stroke-width="1.5"/>
                <line x1="16" y1="2" x2="16" y2="6" stroke="currentColor" stroke-width="1.5"/>
                <line x1="8" y1="2" x2="8" y2="6" stroke="currentColor" stroke-width="1.5"/>
              </svg>
              3月15日 - 3月22日</span>'''
)

# 👥 人数
content = content.replace(
    '<span>👥 2人</span>',
    '''<span>
              <svg class="icon" viewBox="0 0 24 24" width="14" height="14" style="margin-right:4px;vertical-align:middle;">
                <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2" fill="none" stroke="currentColor" stroke-width="1.5"/>
                <circle cx="9" cy="7" r="4" fill="none" stroke="currentColor" stroke-width="1.5"/>
              </svg>
              2人</span>'''
)

# ⭐ 评分
content = content.replace(
    '<span>⭐ 4.8分</span>',
    '''<span>
              <svg class="icon" viewBox="0 0 24 24" width="14" height="14" style="margin-right:4px;vertical-align:middle;">
                <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2" fill="currentColor" stroke="currentColor" stroke-width="0.5"/>
              </svg>
              4.8分</span>'''
)

# ========== 9. 替换 Feature 卡片 Emoji ==========
content = content.replace(
    '<div class="feature-card__icon">🎯</div>',
    '''<div class="feature-card__icon">
              <svg viewBox="0 0 24 24" width="32" height="32" style="color:var(--color-brand-primary);">
                <circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.5"/>
                <circle cx="12" cy="12" r="3" fill="currentColor"/>
                <line x1="12" y1="2" x2="12" y2="6" stroke="currentColor" stroke-width="1.5"/>
                <line x1="12" y1="18" x2="12" y2="22" stroke="currentColor" stroke-width="1.5"/>
                <line x1="2" y1="12" x2="6" y2="12" stroke="currentColor" stroke-width="1.5"/>
                <line x1="18" y1="12" x2="22" y2="12" stroke="currentColor" stroke-width="1.5"/>
              </svg>
            </div>'''
)

content = content.replace(
    '<div class="feature-card__icon">⚡</div>',
    '''<div class="feature-card__icon">
              <svg viewBox="0 0 24 24" width="32" height="32" style="color:var(--color-brand-primary);">
                <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2" fill="currentColor"/>
              </svg>
            </div>'''
)

content = content.replace(
    '<div class="feature-card__icon">🔄</div>',
    '''<div class="feature-card__icon">
              <svg viewBox="0 0 24 24" width="32" height="32" style="color:var(--color-brand-primary);">
                <polyline points="23 4 23 10 17 10" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                <path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </div>'''
)

content = content.replace(
    '<div class="feature-card__icon">💰</div>',
    '''<div class="feature-card__icon">
              <svg viewBox="0 0 24 24" width="32" height="32" style="color:var(--color-brand-primary);">
                <line x1="12" y1="1" x2="12" y2="23" stroke="currentColor" stroke-width="1.5"/>
                <path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6" fill="none" stroke="currentColor" stroke-width="1.5"/>
              </svg>
            </div>'''
)

# ========== 10. 移除/修改假数据统计 ==========
content = content.replace(
    '已有超过10,000名旅行者使用我们的AI规划师',
    '已有数千名旅行者选择我们的AI规划师'
)

# ========== 11. 添加 icon 基础CSS类 ==========
icon_css_class = """
      /* 图标基础样式 */
      .icon {
        width: var(--icon-md);
        height: var(--icon-md);
        fill: currentColor;
        flex-shrink: 0;
      }
      
      .icon-xs { width: var(--icon-xs); height: var(--icon-xs); }
      .icon-sm { width: var(--icon-sm); height: var(--icon-sm); }
      .icon-md { width: var(--icon-md); height: var(--icon-md); }
      .icon-lg { width: var(--icon-lg); height: var(--icon-lg); }
      .icon-xl { width: var(--icon-xl); height: var(--icon-xl); }
      
      .logo-icon {
        width: 28px;
        height: 28px;
        flex-shrink: 0;
      }
"""
# 插入到 </style> 前
content = content.replace("  </style>", icon_css_class + "  </style>")

# ========== 12. 提升特异性 - AI思考动效升级 ==========
# 在AI生成页添加地图路径绘制动效（替换简单的脉冲动效）
old_ai_animation = """        <div class="ai-thinking">
          <div class="ai-thinking__ring"></div>
          <div class="ai-thinking__ring" style="animation-delay: -1s;"></div>
        </div>"""

new_ai_animation = """        <div class="ai-thinking">
          <svg class="ai-map-animation" viewBox="0 0 200 200" width="200" height="200">
            <defs>
              <linearGradient id="pathGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:#3D8BFF;stop-opacity:1" />
                <stop offset="100%" style="stop-color:#7C5CFC;stop-opacity:1" />
              </linearGradient>
            </defs>
            <!-- 地图路径动画 -->
            <circle cx="40" cy="160" r="6" fill="var(--color-brand-primary)">
              <animate attributeName="r" values="6;10;6" dur="2s" repeatCount="indefinite"/>
            </circle>
            <path d="M46 154 Q80 120 100 130 Q130 110 160 100" fill="none" stroke="url(#pathGrad)" stroke-width="3" stroke-dasharray="8 4" stroke-linecap="round">
              <animate attributeName="stroke-dashoffset" values="0;-100" dur="3s" repeatCount="indefinite"/>
            </path>
            <circle cx="160" cy="100" r="8" fill="none" stroke="var(--color-brand-secondary)" stroke-width="2">
              <animate attributeName="r" values="8;16;8" dur="2s" repeatCount="indefinite"/>
              <animate attributeName="opacity" values="1;0;1" dur="2s" repeatCount="indefinite"/>
            </circle>
            <!-- 装饰元素 -->
            <circle cx="80" cy="80" r="3" fill="var(--color-brand-accent)" opacity="0.6">
              <animate attributeName="cy" values="80;75;80" dur="2s" repeatCount="indefinite"/>
            </circle>
            <circle cx="120" cy="60" r="2" fill="var(--color-brand-secondary)" opacity="0.5">
              <animate attributeName="cx" values="120;125;120" dur="2.5s" repeatCount="indefinite"/>
            </circle>
          </svg>
        </div>"""

content = content.replace(old_ai_animation, new_ai_animation)

# ========== 13. 添加地图路径动画的CSS ==========
map_animation_css = """
      
      /* AI地图路径动画 */
      .ai-map-animation {
        width: 200px;
        height: 200px;
      }
      
      @keyframes ai-ring {
        0%, 100% { transform: scale(1); opacity: 0.3; }
        50% { transform: scale(1.3); opacity: 0; }
      }
"""
content = content.replace("  </style>", map_animation_css + "  </style>")

# ========== 14. 提升特异性 - 个性标签视觉升级 ==========
# 将个性标签改为更突出的横幅样式（在CSS中添加）
tag_upgrade_css = """
      
      /* 个性标签升级 - 更突出 */
      .trip-card__tag {
        display: inline-flex;
        align-items: center;
        padding: 6px 16px;
        border-radius: var(--radius-full);
        background: linear-gradient(135deg, var(--color-brand-primary), var(--color-brand-accent));
        color: white;
        font-size: var(--text-tag);
        font-weight: var(--font-weight-medium);
        position: absolute;
        top: 16px;
        left: 16px;
        z-index: 2;
        box-shadow: 0 2px 8px rgba(var(--color-brand-primary-rgb), 0.3);
      }
      
      .trip-card__tag.explorer {
        background: linear-gradient(135deg, #3D8BFF, #6BA5FF);
      }
      
      .trip-card__tag.family {
        background: linear-gradient(135deg, #FF8C42, #FFB07A);
      }
      
      .trip-card__tag.business {
        background: linear-gradient(135deg, #7C5CFC, #A78BFA);
      }
      
      .trip-card__tag.foodie {
        background: linear-gradient(135deg, #FF6B9D, #FF8CB5);
      }
"""
content = content.replace("  </style>", tag_upgrade_css + "  </style>")

# ========== 15. Hero区块添加品牌纹理背景 ==========
# 在hero-section中添加微妙的地图纹理
old_hero_style = """    .hero-section {
      text-align: center;
      padding: 80px 32px;
      background: var(--gradient-bg-hero);
      border-radius: var(--card-radius);
      margin-bottom: var(--space-16);
    }"""

new_hero_style = """    .hero-section {
      text-align: center;
      padding: 80px 32px;
      background: var(--gradient-bg-hero);
      border-radius: var(--card-radius);
      margin-bottom: var(--space-16);
      position: relative;
      overflow: hidden;
    }
    
    .hero-section::before {
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M30 5L55 30L30 55L5 30Z' fill='none' stroke='%233D8BFF' stroke-width='0.5' opacity='0.05'/%3E%3C/svg%3E");
      background-size: 60px 60px;
      pointer-events: none;
    }"""

content = content.replace(old_hero_style, new_hero_style)

# ========== 16. 添加无障碍 focus-visible 样式 ==========
focus_css = """
      
      /* 无障碍 - focus-visible */
      *:focus-visible {
        outline: 2px solid var(--color-brand-primary);
        outline-offset: 2px;
      }
      
      /* 平滑过渡 */
      * {
        transition: background-color 0.3s ease,
                    color 0.3s ease,
                    border-color 0.3s ease,
                    box-shadow 0.3s ease;
      }
"""
content = content.replace("  </style>", focus_css + "  </style>")

# ========== 17. 在页面中显示版本号 ==========
content = content.replace("<title>AI智能旅游规划平台 - 说走就走的AI旅行规划师</title>",
                       "<title>AI智能旅游规划平台 v2 - 说走就走的AI旅行规划师</title>")

# 写回文件
output_path = r"C:\Users\杭州西路大魔王\Documents\workbuddy\AI_travle\ai-travel-prototype-v2.html"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(content)

print(f"✅ v2 文件已生成：{output_path}")
print("修正项：")
print("  1. ✅ Emoji图标 → SVG图标（导航、输入页、方案卡片、Feature卡片）")
print("  2. ✅ 假数据统计已修改")
print("  3. ✅ 深色模式缺失样式已补充")
print("  4. ✅ 圆角已统一（border-radius: 50% → var(--radius-full)）")
print("  5. ✅ CSS硬编码已修复（添加RGB变量）")
print("  6. ✅ AI动效升级（地图路径绘制动画）")
print("  7. ✅ 个性标签视觉升级（更突出的渐变样式）")
print("  8. ✅ Hero区块添加品牌纹理背景")
print("  9. ✅ 无障碍 focus-visible 样式")
print("  10. ✅ 图标基础CSS类（.icon / .icon-*)")
