# coding=utf-8

import volcenginesdkcore
import volcenginesdkcdn
from volcenginesdkcore.rest import ApiException
from dotenv import load_dotenv
import os
import tos
import subprocess
import datetime
import re

load_dotenv('.env.local') # 调试用
# 获取当前脚本的路径
exec_path = os.getcwd()
print('exec_path',exec_path)
# 获取环境变量
TOS_accessKeyId = os.getenv('TOS_accessKeyId')
TOS_accessKeySecret = os.getenv('TOS_accessKeySecret')
TOS_REGION = os.getenv('TOS_REGION')
TOS_ENDPOINT = os.getenv('TOS_ENDPOINT')
TOS_bucket = os.getenv('TOS_bucket')
LOCAL_DIR = os.path.join(exec_path, os.getenv('LOCAL_DIR'))  
REMOTE_DIR  = os.getenv('REMOTE_DIR')
CDN_URL = os.getenv('CDN_URL')

print('TOS_accessKeyId:{}'.format(TOS_accessKeyId))
print('TOS_accessKeySecret:{}'.format(TOS_accessKeySecret))
print('TOS_REGION:{}'.format(TOS_REGION))
print('TOS_ENDPOINT:{}'.format(TOS_ENDPOINT))
print('TOS_bucket:{}'.format(TOS_bucket))
print('LOCAL_DIR:{}'.format(LOCAL_DIR))
print('REMOTE_DIR:{}'.format(REMOTE_DIR))
print('CDN_URL:{}'.format(CDN_URL))


client = tos.TosClientV2(TOS_accessKeyId, TOS_accessKeySecret, TOS_ENDPOINT, TOS_REGION)


def uploadTOS(root_dir,sub_dir=''):
    current_dir = os.path.join(root_dir,sub_dir)
    list = os.listdir(current_dir)
    for i in list:
        path = os.path.join(current_dir, i)
        if os.path.isdir(path):
            uploadTOS(root_dir,os.path.join(sub_dir,i))

        if os.path.isfile(path):
            object_path = os.path.join(root_dir,sub_dir,i)
            object_key = os.path.join(REMOTE_DIR,sub_dir, i).replace('\\', '/')
            print('path:{}'.format(object_path),'->',object_key)
            client.put_object_from_file(TOS_bucket, object_key, object_path)

def refreshCDN(url):
    # 注意示例代码安全，代码泄漏会导致AK/SK泄漏，有极大的安全风险。
    configuration = volcenginesdkcore.Configuration()
    configuration.ak = TOS_accessKeyId
    configuration.sk = TOS_accessKeySecret
    configuration.region = TOS_REGION
    # set default configuration
    volcenginesdkcore.Configuration.set_default(configuration)
    # use global default configuration
    api_instance = volcenginesdkcdn.CDNApi()
    submit_refresh_task_request = volcenginesdkcdn.SubmitRefreshTaskRequest(
            type='dir',
            urls=url,
        )
    try:
        # 复制代码运行示例，请自行打印API返回值。
        res = api_instance.submit_refresh_task(submit_refresh_task_request)
        print(url)
        # print(res)
    except ApiException as e:
        # 复制代码运行示例，请自行打印API错误信息。
        print("Exception when calling api: %s\n" % e)
        pass

try:
   
    # 上传到对象存储并刷新CDN
    uploadTOS(LOCAL_DIR)
    refreshCDN(CDN_URL)
except tos.exceptions.TosClientError as e:
    # 操作失败，捕获客户端异常，一般情况为非法请求参数或网络异常
    print('fail with client error, message:{}, cause: {}'.format(e.message, e.cause))
except tos.exceptions.TosServerError as e:
    # 操作失败，捕获服务端异常，可从返回信息中获取详细错误信息
    print('fail with server error, code: {}'.format(e.code))
    # request id 可定位具体问题，强烈建议日志中保存
    print('error with request id: {}'.format(e.request_id))
    print('error with message: {}'.format(e.message))
    print('error with http code: {}'.format(e.status_code))
    print('error with ec: {}'.format(e.ec))
    print('error with request url: {}'.format(e.request_url))
except Exception as e:
    print('fail with unknown error: {}'.format(e))