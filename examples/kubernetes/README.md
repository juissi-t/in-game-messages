# Running in Kubernetes

This example sends new messages from a game to Slack every 15 minutes using a [CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/).

1. Set the game, race and Slack channel IDs, and the latest version of the tool in `kustomization.yaml`.
2. Copy `secret.env.example` to `secret.env` and fill in your credentials. Don't commit the file.
3. Deploy to the current namespace:

   ```console
   % kubectl apply -k .
   ```

To try it without waiting for the schedule, start a job manually and follow its logs:

```console
% kubectl create job --from=cronjob/in-game-messages manual-run
% kubectl logs --follow job/manual-run
```

The job fails if the messages can't be fetched or sent (in versions after 1.0.0), so you can use your usual monitoring for failed jobs.

## Sent messages

Sent messages are stored in a mailbox file in the persistent volume. All messages are sent again if you delete the volume. The first run sends all earlier messages of the game.

To send only new messages from now on, run the tool once with the `--mark-as-sent` option before the first scheduled run (in versions after 1.0.0). Set `suspend: true` in `cronjob.yaml` before deploying, and then:

```console
% kubectl create job mark-as-sent --from=cronjob/in-game-messages --dry-run=client -o json \
    | jq '.spec.template.spec.containers[0].command += ["--mark-as-sent"]' \
    | kubectl apply -f -
```

Set `suspend: false` and deploy again when the job has completed.

## Discord

To send messages to Discord instead, change the command in `cronjob.yaml` to `["in-game-messages", "send", "discord"]`. Replace `SLACK_CHANNEL_ID` with `DISCORD_CHANNEL_ID`, and `SLACK_BOT_TOKEN` with `DISCORD_BOT_TOKEN`. Use `DISCORD_USER_IDS` to add users to threads.

To use a Discord webhook, change the command to `["in-game-messages", "send", "discord-webhook"]`, remove `SLACK_CHANNEL_ID`, and replace `SLACK_BOT_TOKEN` with `DISCORD_WEBHOOK_URL`.

Use a separate volume for each service, as the mailbox file contains message IDs of the service. To send messages from all your running games, add `--all-running` to the command in `cronjob.yaml`. You can then remove the game and race IDs from `kustomization.yaml`. To send messages to several services or to game-specific channels, deploy the example multiple times with a different [name suffix](https://kubectl.docs.kubernetes.io/references/kustomize/kustomization/namesuffix/).
