from json import JSONDecodeError

from httpx import AsyncClient

from src.models import SubscriptionsOrm


class SubsReader:
    async def get_sub_content(self, http_client: AsyncClient, subs_info: SubscriptionsOrm | list[SubscriptionsOrm]):
        """
        Get and merge content of one or multiple subscription links
        :param http_client: Httpx client for sending requests
        :param subs_info: one or multiple subscription links

        :return: A list of subscriptions (format: dict)
        """
        sub_stats = {
            "success_get": 0,
            "failed_get": 0,
            "proxy_count": 0,
        }

        all_subs_content = list()

        if isinstance(subs_info, SubscriptionsOrm):
            subs_info = list[subs_info]

        for sub_info in subs_info:
            sub_resp = await http_client.get(
                sub_info.url,
                headers=sub_info.device_headers
            )

            try:
                content: list[dict] = sub_resp.json()
            except JSONDecodeError:
                sub_stats["failed_get"] += 1
                continue

            all_subs_content += content

            sub_stats["success_get"] += 1
            sub_stats["proxy_count"] += len(content)

        result_text = []
        stat_proxy_config = {"remarks": f"✅ Добавлено подписок: {sub_stats['success_get']}",
                                 "inbounds": [], "outbounds": []}
        [stat_proxy_config] + all_subs_content

        if sub_stats["failed_get"] > 0:
            stat_proxy_config = {"remarks": f"❌ Не удалось добавить: {sub_stats['failed_get']}",
                                     "inbounds": [], "outbounds": []}

            [stat_proxy_config] + all_subs_content







