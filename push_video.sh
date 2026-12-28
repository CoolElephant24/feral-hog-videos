#!/bin/bash
# bash push_video.sh NAME [repo dir] : makes NAME.mp4 the only file on the `videos` branch (a hand-off to Chime, not an archive).
set -e
N=$1; R=${2:-/home/claude/feral-hog-videos}; F=$(realpath $N.mp4); [ $(stat -c %s $F) -lt 50000000 ]
cd $R; git fetch -q origin; git worktree remove --force /tmp/vid 2>/dev/null || true; rm -rf /tmp/vid; git worktree prune
git worktree add -q --detach /tmp/vid; cd /tmp/vid; git checkout -q --orphan tmpvid; git rm -rfq . ; cp $F .; git add $N.mp4
git commit -qm "Add $N Short"; git push -q --force origin HEAD:refs/heads/videos
cd $R; git worktree remove --force /tmp/vid; git branch -D tmpvid -q
echo "https://raw.githubusercontent.com/CoolElephant24/feral-hog-videos/videos/$N.mp4"
