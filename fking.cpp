#define _CRT_SECURE_NO_WARNINGS 
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define max_name 100
#define max_major 20
#define max_num 100
// 专业结构体
typedef struct {
    char majorname[max_name];
    int rank[4];
} Major;
// 学校结构体
typedef struct {
    char schoolname[max_name];
    int count;
    Major majors[max_major];
} School;

void changeMajor(School* school) {
    char changename[max_name];
    printf("请输入要修改的专业：");
    scanf("%99s", changename);
    for (int i = 0; i < school->count; i++) {
        if (strcmp(school->majors[i].majorname, changename) == 0) {
            printf("请输入新的近四年位次：");
            scanf("%d %d %d %d",
                &school->majors[i].rank[0],
                &school->majors[i].rank[1],
                &school->majors[i].rank[2],
                &school->majors[i].rank[3]);
            printf("Successfully\n");
            return;
        }
    }printf("未找到该专业\n");
}
void addMajor(School* school) {
    if (school->count >= max_major) {
        printf("专业数量已到达上限");
        return;
    }Major* m = &school->majors[school->count];
    printf("请输入新专业名称：");
    scanf("%99s", m->majorname);
    printf("请输入4个位次数据：");
    scanf("%d %d %d %d",
        &m->rank[0],
        &m->rank[1],
        &m->rank[2],
        &m->rank[3]);
    school->count++;
    printf("专业添加成功！\n");
}

void deleteMajor(School* school) {
    char dname[max_name];
    printf("请输入要删除的专业名称：");
    scanf("%99s", dname);
    int index = -1;
    for (int i = 0; i < school->count; i++) {
        if (strcmp(school->majors[i].majorname, dname) == 0) {
            index = i;
            break;
        }
    }
    if (index == -1) {
        printf("未找到该专业！\n");
        return;
    }
    for (int i = index; i < school->count - 1; i++) {
        school->majors[i] = school->majors[i + 1];
    }
    school->count--;
    printf("成功删除专业！！\n");
}

void write( School schools[], int count) {
    FILE* fp = fopen("data.txt", "w");
    if (!fp) {
        printf("无法写入文件！\n");
        return;
    }
    for (int i = 0; i < count; i++) {
        fprintf(fp, "%s %d\n", schools[i].schoolname, schools[i].count);

        for (int j = 0; j < schools[i].count; j++) {
            fprintf(fp, "%s %d %d %d %d\n",
                schools[i].majors[j].majorname,
                schools[i].majors[j].rank[0],
                schools[i].majors[j].rank[1],
                schools[i].majors[j].rank[2],
                schools[i].majors[j].rank[3]);
        }
    }

    fclose(fp);
    printf("数据已成功保存到文件！\n");
}
int main() {
    FILE* fp = fopen("data.txt", "r");
    if (fp == NULL) {
        printf("无法打开文件 data.txt！\n");
        return 1;
    }
    School schools[max_num];
    int schoolIndex = 0;
    // 读取所有学校
    while (schoolIndex < max_num) {
        // 读取学校名 + 专业数量
        int ret = fscanf(fp, "%99s %d",
            schools[schoolIndex].schoolname,
            &schools[schoolIndex].count);
        if (ret != 2) {
            break; // 文件读完或格式错误
        }
        // 读取该学校的专业
        for (int i = 0; i < schools[schoolIndex].count; i++) {
            ret = fscanf(fp, "%99s %d %d %d %d",
                schools[schoolIndex].majors[i].majorname,
                &schools[schoolIndex].majors[i].rank[0],
                &schools[schoolIndex].majors[i].rank[1],
                &schools[schoolIndex].majors[i].rank[2],
                &schools[schoolIndex].majors[i].rank[3]);
            if (ret != 5) {
                printf("专业数据读取失败！\n");
                fclose(fp);
                return 1;
            }
        }
        schoolIndex++;
    }
    fclose(fp);

    //// ========== 输出验证 ==========
    //for (int i = 0; i < schoolIndex; i++) {
    //    printf("学校：%s\n", schools[i].schoolname);
    //    printf("专业数量：%d\n", schools[i].count);

    //    for (int j = 0; j < schools[i].count; j++) {
    //        printf("  专业：%-20s | %d %d %d %d\n",
    //            schools[i].majors[j].majorname,
    //            schools[i].majors[j].rank[0],
    //            schools[i].majors[j].rank[1],
    //            schools[i].majors[j].rank[2],
    //            schools[i].majors[j].rank[3]);
    //    }
    //    printf("\n");
    //}
    char inputSchool[max_name];
    printf("请输入要查询的大学名称：");
    scanf("%99s", inputSchool);
    int found = 0;
    int choice = 0;
    for (int i = 0; i < schoolIndex; i++) {
        if (strcmp(schools[i].schoolname, inputSchool) == 0) {
            found = 1;
            printf("\n学校：%s\n", schools[i].schoolname);
            for (int j = 0; j < schools[i].count; j++) {
                printf("  专业：%-20s | %d %d %d %d\n",
                    schools[i].majors[j].majorname,
                    schools[i].majors[j].rank[0],
                    schools[i].majors[j].rank[1],
                    schools[i].majors[j].rank[2],
                    schools[i].majors[j].rank[3]);
            }
        
            printf("\n请选择操作：1-修改专业位次 2-添加专业及位次 3-删除专业:") ;
            scanf("%d", &choice);
            if (choice == 1)
                changeMajor(&schools[i]);
            else if (choice == 2)
                addMajor(&schools[i]);
            else if (choice == 3)
                deleteMajor(&schools[i]);
            else
                printf("666你瞎啊让你填1和2");
            break;
        }
    }
    if (!found) {
        printf("未找到该大学：%s\n", inputSchool);
    }
    if((choice == 1)|| (choice == 2) || (choice == 3))write(schools, schoolIndex);
    return 0;
}




