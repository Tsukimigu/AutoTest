import ddddocr
import base64

import requests
from PIL import Image
import jsonpath
import pytest
import os

def send_req_captcha():
    # 获取验证码的接口
    payload ={
        "method":"get",
        "url":os.environ['URL']+"/auth/captcha"
    }
    res = requests.request(**payload)
    sn = jsonpath.jsonpath(res.json(),"$..sn")[0]
    print(type(sn))
    image = jsonpath.jsonpath(res.json(),"$..image")[0]

    return sn,image

def dddd_ocr_text(image):
    # 步骤一，拆分数据images
    encode_data=image.split(',')[1]

    # 步骤而，解码
    decode_data=base64.b64decode(encode_data)

    # 通过ddddocr识别图片元数据
    ocr = ddddocr.DdddOcr()
    text=ocr.classification(decode_data)
    return text

# 提取出来的存放sn和captcha文本
sn_captcha_text={}

nums=0


def get_sn_captcha():
    global nums

    if os.environ["EVN"]=="prod":

        global nums
        if not sn_captcha_text or nums % 2 ==0:
            # 将第一次请求验证码的接口返回的sn和captcha全存入字典中
            sn,image=send_req_captcha()
            sn_captcha_text["sn"]=sn
            captcha = dddd_ocr_text(image)
            sn_captcha_text["captcha"]=captcha

        nums+=1

        return  sn_captcha_text

    elif os.environ["EVN"]=="test":
        sn = send_req_captcha()[0]
        sn_captcha_text["sn"] = sn
        # captcha = dddd_ocr_text(image)
        # 测试环境将验证码固定，便于测试
        sn_captcha_text["captcha"] = "aaaa"

        return sn_captcha_text




if __name__ == '__main--':
        pass