import pandas as pd

def extract_shanxi_data():
    # 读取山西编号清单
    df_codes = pd.read_excel('53486-53878编号清单.xlsx')
    print('=== 山西编号清单 ===')
    print(f'行数: {len(df_codes)}, 列数: {len(df_codes.columns)}')
    print('列名:', df_codes.columns.tolist())
    print('前5行数据:')
    print(df_codes.head())
    print()

    # 获取编号列（假设第一列是编号）
    code_column = df_codes.columns[0]
    shanxi_codes = set(df_codes[code_column].astype(str).tolist())
    print(f'山西地区编号数量: {len(shanxi_codes)}')
    print(f'部分编号示例: {list(shanxi_codes)[:10]}')
    print()

    # 读取全国数据
    df_data = pd.read_excel('SURF_CLI_CHN_MUL_DAY-PRE-13011-201410.xlsx')
    print('=== 全国数据 ===')
    print(f'行数: {len(df_data)}, 列数: {len(df_data.columns)}')
    print('列名:', df_data.columns.tolist())
    print('前5行数据:')
    print(df_data.head())
    print()

    # 获取第一列作为编号列
    id_column = df_data.columns[0]
    print(f'编号列名称: {id_column}')

    # 将数据中的编号转换为字符串以便匹配
    df_data[id_column] = df_data[id_column].astype(str)

    # 筛选山西地区数据
    shanxi_data = df_data[df_data[id_column].isin(shanxi_codes)]
    print(f'=== 筛选结果 ===')
    print(f'山西地区数据行数: {len(shanxi_data)}')
    print('前5行数据:')
    print(shanxi_data.head())
    print()

    # 保存结果
    output_filename = '山西地区降水量数据.xlsx'
    shanxi_data.to_excel(output_filename, index=False)
    print(f'数据已保存到: {output_filename}')

if __name__ == '__main__':
    extract_shanxi_data()
