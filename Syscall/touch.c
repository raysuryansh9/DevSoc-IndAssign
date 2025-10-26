#include <stdio.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/stat.h>
#include <string.h>

int main(int argc, char *argv[]) {
    if (argc < 2 || argc > 3) {
        fprintf(stderr, "Usage: %s [-c] <filename>\n", argv[0]);
        return 1;
    }

    const char *filename;
    int flags = O_WRONLY;
    int no_create = 0;

    if (argc == 3 && strcmp(argv[1], "-c") == 0) {
        no_create = 1;
        filename = argv[2];
    } else {
        filename = argv[1];
    }

    if (!no_create) {
        flags |= O_CREAT;
    }
    
    mode_t permissions = S_IRUSR | S_IWUSR;
    int fd = open(filename, flags, permissions);

    if (fd == -1) {
        if (!no_create) {
             perror("open failed");
        }
        return 1;
    }

    if (close(fd) == -1) {
        perror("close failed");
        return 1;
    }

    return 0;
}