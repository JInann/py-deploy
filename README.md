# Py-Deploy
## 项目概述
本项目是一个基于 Python 的工具，用于将文件发布到火山引擎 TOS（对象存储）并自动刷新 CDN。支持通过 Docker 构建镜像，并集成到 CI/CD 流程中。
## 快速开始
### 1. 构建 Docker 镜像
运行以下命令构建 Docker 镜像：
```bash
  docker build . -t tos-python-deploy
```
该命令将在当前目录下生成 `tos-python-deploy:latest` 镜像，可使用 `--build-arg` 设置镜像元数据，例如镜像名字。

### 2. 运行容器
运行容器时，需要设置以下环境变量：
```bash
TOS_accessKeyId = "--TOS_accessKeyId--"
TOS_accessKeySecret = "--TOS_accessKeySecret--"
TOS_REGION = "" # cn-shanghai
TOS_ENDPOINT = "" # tos-cn-shanghai.volces.com
TOS_bucket = "" # py-deploy-test1
LOCAL_DIR = "" # pre
REMOTE_DIR = "" # demo
CDN_URL = "" #
```
### 3. CI/CD 集成
在 CI/CD 流程中，可以直接使用构建好的镜像。例如，在 GitHub Actions 中：
```yaml
  - name: Deploy to TOS and refresh CDN
    env:
      TOS_accessKeyId: ${{ secrets.TOS_accessKeyId }}
      TOS_accessKeySecret: ${{ secrets.TOS_accessKeySecret }}
      TOS_REGION: ${{ secrets.TOS_REGION }}
      TOS_ENDPOINT: ${{ secrets.TOS_ENDPOINT }}
      TOS_bucket: ${{ secrets.TOS_bucket }}
      LOCAL_DIR: ${{ secrets.LOCAL_DIR }}
      REMOTE_DIR: ${{ secrets.REMOTE_DIR }}
      CDN_URL: ${{ secrets.CDN_URL }}
```


|      |      |      |
|-------|------|------|
| `TOS_accessKeyId` | 火山引擎 的 accessKeyId | 是 |
| `TOS_accessKeySecret` | 火山引擎 的 accessKeySecret | 是 |
| `TOS_REGION` | tos 区域 | 是 |
| `TOS_ENDPOINT` |tos 接入点| 是 |
| `TOS_bucket` | bucket 名称 | 是 |
| `LOCAL_DIR` | 要上传的本地目录 | 是 |
| `REMOTE_DIR` | 上传后的目录 | 是 |
| `CDN_URL` | CDN 刷新目录 | 是 |

## 注意事项
1. 确保 Docker 已安装并运行。
3. 如需自定义发布逻辑，请修改项目代码后重新构建镜像。