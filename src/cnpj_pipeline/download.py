# 1. Config at the top: share URL, reference month, file name, free space margin
# 2. Build the paths (final and .part) from the project root
# 3. If the final file exists, print "already downloaded" and exit with code 0
# 4. Request only the headers to get the file size; on error, print a clear message and exit
# 5. Check free space: file size plus margin
# 6. Create the destination folder
# 7. Download in chunks to the .part file, with a timeout
# 8. Check the size and whether the zip opens
# 9. On success: rename to the final name, print a summary and exit with code 0
# 10. On failure: keep the .part, print where it is and what failed, and exit with an error code