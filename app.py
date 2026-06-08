import streamlit as st
from openai import OpenAI
import os
import pandas as pd

# 初始化 OpenAI 客户端 (适配 DeepSeek API)
# 优先使用环境变量，如果未配置，可以在页面侧边栏手动输入
api_key = os.environ.get("DEEPSEEK_API_KEY", "")

st.set_page_config(page_title="HR AI Copilot", page_icon="🤖", layout="wide")

# --- 侧边栏配置 ---
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/bot.png", width=80)
    st.title("⚙️ 设置")
    user_api_key = st.text_input("DeepSeek API Key (可选)", value=api_key, type="password", help="如果您没有在环境变量中配置，请在此处填入您的 DeepSeek API Key")
    if user_api_key:
        # 接入 DeepSeek，需要配置 base_url
        client = OpenAI(api_key=user_api_key, base_url="https://api.deepseek.com")
    else:
        client = None
    
    st.markdown("---")
    st.markdown("💡 **使用提示**")
    st.markdown("- 该系统用于展示大模型在 HR 场景的提效能力。")
    st.markdown("- 包含自然语言生成与非结构化数据分析两个核心场景。")
    st.markdown("- 当前系统已无缝接入 **DeepSeek** 大模型。")

# --- 主页面 ---
st.title("🚀 HR 智能提效工作台 (AI Demo)")
st.markdown("这是一个专为分享会设计的 AI 提效 Demo，展示大模型在人力资源与数据分析中的落地场景。")

tab1, tab2 = st.tabs(["📝 智能 JD 与面试助手", "📊 员工反馈洞察分析"])

# --- Tab 1: 智能 JD 与面试助手 ---
with tab1:
    st.header("智能 JD 与面试助手")
    st.markdown("输入简单的岗位需求，AI 自动扩写专业 JD，并生成配套的情景面试题。")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        job_title = st.text_input("岗位名称", "出海合规法务专员")
        job_req = st.text_area("简单需求描述 (一句话)", "需要懂海外公司法，英语好，能独立审查合同。")
    
    if st.button("✨ 一键生成 JD 与面试题", key="btn_jd"):
        if not client:
            st.error("请先在左侧边栏配置您的 DeepSeek API Key！")
        else:
            with st.spinner("DeepSeek 正在疯狂思考中..."):
                try:
                    prompt = f"""
                    你是一个资深HR。请根据以下信息：
                    岗位名称：{job_title}
                    简单需求：{job_req}
                    
                    请输出：
                    ### 1. 专业的岗位职责 (3-4条)
                    ### 2. 任职要求 (3-4条)
                    ### 3. 结构化面试题（3道题，包含考察意图）
                    """
                    response = client.chat.completions.create(
                        model="deepseek-chat",
                        messages=[{"role": "user", "content": prompt}],
                        temperature=0.7
                    )
                    st.success("生成成功！")
                    st.markdown(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"调用 API 时出错: {str(e)}")

# --- Tab 2: 员工反馈洞察分析 ---
with tab2:
    st.header("员工反馈数据洞察")
    st.markdown("自动分析非结构化文本数据，提取核心情绪与高频痛点。")
    
    # 模拟数据
    data = {
        "部门": ["研发部", "销售部", "研发部", "市场部", "销售部", "行政部"],
        "反馈内容": [
            "最近项目赶进度，天天加班到晚上10点，太累了。",
            "报销流程太繁琐了，贴发票要弄半天，希望能简化。",
            "食堂的饭菜最近太油腻，希望能增加些轻食选项。",
            "跨部门沟通成本太高，很多时候找不到对应负责人。",
            "业绩压力很大，但客户线索质量在下降，希望能有更多支持。",
            "办公室空调太冷了，希望能调高一点。"
        ]
    }
    df = pd.DataFrame(data)
    
    st.subheader("📝 原始数据 (Mock Data)")
    st.dataframe(df, use_container_width=True)
    
    if st.button("🧠 AI 情感与痛点分析", key="btn_insight"):
        if not client:
            st.error("请先在左侧边栏配置您的 DeepSeek API Key！")
        else:
            with st.spinner("DeepSeek 正在深度分析文本数据..."):
                try:
                    feedbacks = "\n".join([f"- {row['部门']}: {row['反馈内容']}" for _, row in df.iterrows()])
                    prompt = f"""
                    你是一个数据分析师兼HRBP。请分析以下员工反馈数据：
                    {feedbacks}
                    
                    请输出：
                    ### 1. 整体情绪倾向
                    （总结积极、中立、消极的比例及整体氛围）
                    
                    ### 2. 核心痛点归因
                    （提炼出3个最核心的痛点，并简述原因）
                    
                    ### 3. 管理层建议
                    （给管理层的一条可落地的改进建议）
                    """
                    response = client.chat.completions.create(
                        model="deepseek-chat",
                        messages=[{"role": "user", "content": prompt}],
                        temperature=0.3
                    )
                    st.success("分析完成！")
                    st.markdown(response.choices[0].message.content)
                except Exception as e:
                    st.error(f"调用 API 时出错: {str(e)}")
