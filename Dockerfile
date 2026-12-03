FROM ghcr.io/astral-sh/uv:0.13.12 AS uv

FROM python:3.14.10-slim-trixie AS build

COPY --from=uv /uv /usr/local/bin/uv
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    UV_PYTHON=/usr/local/bin/python3 \
    UV_PROJECT_ENVIRONMENT=/opt/in-game-messages

WORKDIR /build

# Install dependencies separately to cache them between source code changes
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project

COPY README.md LICENSE ./
COPY in_game_messages ./in_game_messages/
RUN uv sync --locked --no-dev --no-editable

FROM python:3.14.10-slim-trixie

COPY --from=build /opt/in-game-messages /opt/in-game-messages
ENV PATH="/opt/in-game-messages/bin:$PATH"

WORKDIR /in-game-messages

CMD [ "in-game-messages" ]
