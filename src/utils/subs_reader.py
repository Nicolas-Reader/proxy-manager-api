from json import JSONDecodeError

from httpx import AsyncClient

from src.models.orm import SubscriptionsOrm


class SubsReader:
    @staticmethod
    async def get_sub_content(http_client: AsyncClient, subs_info: SubscriptionsOrm | list[SubscriptionsOrm]) -> list[dict]:
        """
        Get and merge content of one or multiple subscription links
        :param http_client: Httpx client for sending requests
        :param subs_info: one or multiple subscription links

        :return: A list of subscriptions (sub format: dict)
        """
        if isinstance(subs_info, SubscriptionsOrm):
            subs_info = [subs_info]

        subs_content = []

        worked_subs_count = 0
        proxy_count = 0

        for sub_info in subs_info:
            sub_resp = await http_client.get(
                sub_info.url, headers=sub_info.device_headers
            )

            try: content: list[dict] = sub_resp.json()
            except JSONDecodeError:
                continue

            subs_content += content

            worked_subs_count += 1
            proxy_count += len(content)

        subs_content.insert(0, {"remarks": f"✅ Добавлено подписок: {worked_subs_count} ({proxy_count})"})
        if len(subs_info) != worked_subs_count:
            subs_content.insert(1, {"remarks": f"❌ Не удалось добавить: {len(subs_info) - worked_subs_count}"})

        return subs_content







