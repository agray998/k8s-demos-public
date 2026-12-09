cat - >> Containerfile <<EOF
FROM docker.io/library/alpine
RUN apk update && apk add libcap
EOF

podman build -t $repo/alpine .
podman push $repo/alpine

echo "Now change seconapp pod's image to $repo/alpine"
