# -*- coding:utf-8 -*-

import sqlite3
import json

db_name = 'staff_manager'

conn = sqlite3.connect(db_name + '.db', check_same_thread=False)
cursor = conn.cursor()

def initJobs():
    jobs = [
        'Web前端',
        'Java后台',
        'Android',
        'iOS',
        '测试',
        '产品经理',
        'UI设计',
        '运维'
    ]
    
    for job in jobs:
        try:
            sql = "insert into t_job (name) VALUES (?)"
            cursor.execute(sql, (job,))
            print(f'添加职位: {job}')
        except Exception as e:
            print(f'添加职位 {job} 失败: {e}')
    
    conn.commit()

def initStaffs():
    staffs = [
        {
            'name': '张三',
            'job': 1,
            'company': '阿里巴巴',
            'education': 3,
            'gender': '男',
            'birth_year': 1990,
            'hometown': '北京',
            'address': '北京市朝阳区',
            'marriage': 1,
            'phone': '13800138001',
            'email': 'zhangsan@example.com',
            'qq': '123456789',
            'wechat': 'zhangsan_wx',
            'experience': '5年Web前端开发经验，熟悉React、Vue等框架',
            'contact_logs': '2024-01-15 初次沟通\n2024-01-20 技术面试'
        },
        {
            'name': '李四',
            'job': 2,
            'company': '腾讯',
            'education': 4,
            'gender': '男',
            'birth_year': 1988,
            'hometown': '上海',
            'address': '上海市浦东新区',
            'marriage': 1,
            'phone': '13800138002',
            'email': 'lisi@example.com',
            'qq': '987654321',
            'wechat': 'lisi_wx',
            'experience': '7年Java后台开发经验，精通Spring Boot、微服务',
            'contact_logs': '2024-02-01 初次沟通'
        },
        {
            'name': '王芳',
            'job': 3,
            'company': '字节跳动',
            'education': 3,
            'gender': '女',
            'birth_year': 1995,
            'hometown': '广州',
            'address': '广州市天河区',
            'marriage': 0,
            'phone': '13800138003',
            'email': 'wangfang@example.com',
            'qq': '456789123',
            'wechat': 'wangfang_wx',
            'experience': '3年Android开发经验',
            'contact_logs': ''
        },
        {
            'name': '赵六',
            'job': 5,
            'company': '百度',
            'education': 2,
            'gender': '男',
            'birth_year': 1992,
            'hometown': '深圳',
            'address': '深圳市南山区',
            'marriage': 0,
            'phone': '13800138004',
            'email': 'zhaoliu@example.com',
            'qq': '789123456',
            'wechat': 'zhaoliu_wx',
            'experience': '4年软件测试经验',
            'contact_logs': '2024-02-10 技术面试\n2024-02-15 终面'
        },
        {
            'name': '陈静',
            'job': 6,
            'company': '美团',
            'education': 3,
            'gender': '女',
            'birth_year': 1993,
            'hometown': '杭州',
            'address': '杭州市西湖区',
            'marriage': 1,
            'phone': '13800138005',
            'email': 'chenjing@example.com',
            'qq': '321654987',
            'wechat': 'chenjing_wx',
            'experience': '5年产品经理经验',
            'contact_logs': ''
        }
    ]
    
    for staff in staffs:
        try:
            keys = ','.join(staff.keys())
            placeholders = ','.join(['?' for _ in staff.values()])
            sql = f"INSERT INTO t_staff ({keys}) values ({placeholders})"
            cursor.execute(sql, tuple(staff.values()))
            print(f'添加员工: {staff["name"]}')
        except Exception as e:
            print(f'添加员工 {staff["name"]} 失败: {e}')
    
    conn.commit()

def checkExistingData():
    cursor.execute('SELECT COUNT(*) FROM t_job')
    job_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM t_staff')
    staff_count = cursor.fetchone()[0]
    
    print(f'当前职位数量: {job_count}')
    print(f'当前员工数量: {staff_count}')
    
    return job_count, staff_count

if __name__ == '__main__':
    print('开始初始化数据...')
    job_count, staff_count = checkExistingData()
    
    if job_count == 0:
        initJobs()
    else:
        print('职位数据已存在，跳过初始化')
    
    if staff_count == 0:
        initStaffs()
    else:
        print('员工数据已存在，跳过初始化')
    
    print('\n数据初始化完成！')
    checkExistingData()
