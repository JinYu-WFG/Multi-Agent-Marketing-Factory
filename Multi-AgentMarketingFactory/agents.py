import os
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field

# 初始化模型（请替换你的API KEY）
llm = ChatOpenAI(model="gpt-4-turbo", temperature=0.7)

class MarketingContent(BaseModel):
    strategy: str = Field(description="核心营销策略")
    xhs_content: str = Field(description="小红书风格文案")
    tiktok_script: str = Field(description="抖音短视频脚本")
    taobao_detail: str = Field(description="淘宝详情页文案")

def generate_marketing_factory(product_name: str, features: str, target_audience: str):
    # 1. 导演 Agent：制定策略
    strategy_prompt = ChatPromptTemplate.from_template(
        "你是一个资深电商总监。产品：{product}，核心卖点：{features}，目标人群：{audience}。"
        "请制定一个跨平台的营销策略，找出用户痛点和最吸引人的钩子(Hook)。"
    )
    strategy_chain = strategy_prompt | llm
    strategy_res = strategy_chain.invoke({"product": product_name, "features": features, "audience": target_audience})
    strategy_text = strategy_res.content

    # 2. 内容 Agent 阵列：生成具体文案
    content_prompt = ChatPromptTemplate.from_template(
        "基于以下策略：{strategy}\n\n"
        "请分别为以下平台生成内容：\n"
        "1. 小红书：要有Emoji，标题吸引人，包含热门标签。\n"
        "2. 抖音：包含黄金3秒开头、中间反转和CTA动作引导。\n"
        "3. 淘宝：突出利益点、规格和售后保障。\n"
        "严格按照JSON格式输出。"
    )
    
    # 这里通过结构化输出确保格式
    structured_llm = llm.with_structured_output(MarketingContent)
    final_content = structured_llm.invoke(content_prompt.format(strategy=strategy_text))
    
    return final_content