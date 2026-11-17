from trove_classifiers import classifiers

my_list = [
    "Development Status :: 3 - Alpha",
    "Environment :: X11 Applications :: Qt",
    "Environment :: Win32 (MS Windows)",
    "Environment :: MacOS X",
    "Intended Audience :: Developers",
    "Operating System :: OS Independent",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Topic :: Software Development :: User Interfaces",
    "Topic :: Desktop Environment",
    "Typing :: Typed",
]

for c in my_list:
    if c not in classifiers:
        print(f"❌ 非法：{c}")
    else:
        print(f"✅ 合法：{c}")
