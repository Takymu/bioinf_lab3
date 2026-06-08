import subprocess
from clearml import Task

task = Task.init(project_name="Homework3", task_name="Bioinformatics Pipeline Run")

def run_mapping():
    print("Запуск картирования...")
    with open("sample.sam", "w") as sam_out:
        subprocess.run(["bwa", "mem", "micro_hg38.fa", "sample_1.fastq.gz", "sample_2.fastq.gz"], stdout=sam_out, check=True)
    
    print("Конвертация в BAM...")
    with open("sample.bam", "w") as bam_out:
        subprocess.run(["samtools", "view", "-S", "-b", "sample.sam"], stdout=bam_out, check=True)

def run_validation():
    print("Расчет flagstat...")
    with open("flagstat.txt", "w") as flag_out:
        subprocess.run(["samtools", "flagstat", "sample.bam"], stdout=flag_out, check=True)
    
    print("Проверка порога...")
    subprocess.run(["bash", "check_mapping.sh"], check=True)

if __name__ == "__main__":
    print("--- ШАГ 1: КАРТИРОВАНИЕ ---")
    run_mapping()
    
    print("--- ШАГ 2: ВАЛИДАЦИЯ ---")
    run_validation()
    
    print("Пайплайн успешно завершен!")