#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main() {
    setuid(0);
    setgid(0);
    
    printf("--- Información del sistema ---\n");
    system("ls -l /root");
    
    return 0;
}
