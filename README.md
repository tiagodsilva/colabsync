A simple script to sync files from your local Python library into your (potentially) GPU-powered Google Colab session.

*Important*: Colab CLI currently requires jupyter-kernel-client<1.0.0 (see [issue](https://github.com/googlecolab/google-colab-cli/issues/94)).

Example:  

```sh
colab new --gpu t4 -s dev

source colabsync.sh 

colab exec -f examples/main.py

colab stop -s dev
```

The observed output should resemble the following: 

```
[colab] Creating session 'dev'...
[colab] Session READY.
[colab] Using unique session 'dev'.
[colab] Uploaded '/tmp/repo.tgz' to '/content/repo.tgz'
[colab] Using unique session 'dev'.
ok 18 files
[colab] Using unique session 'dev'.
[CudaDevice(id=0)]
16.196697
[colab] Stopping session 'dev'...
[colab] Session terminated.
```

*Observation*: This is only appropriate if your repository fits into the default limit that Colab allows for uploads (possibly a couple of MBs).
