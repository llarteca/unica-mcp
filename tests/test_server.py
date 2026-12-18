import sys
import unittest
from unittest.mock import patch
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from unica_mcp import public
from unica_mcp.server import list_services, exam_booking_portal

HTML = '<html><nav>hidden</nav><main><h1>Esami</h1><p>Appelli disponibili.</p><script>noise</script><a href="/info">Dettagli</a><a href="javascript:alert(1)">bad</a></main></html>'

class PublicTests(unittest.TestCase):
    def setUp(self):
        public._CACHE.clear()

    def test_extract(self):
        result = public.extract(HTML, "https://www.unica.it/esami")
        self.assertIn("Appelli disponibili.", result["text"])
        self.assertNotIn("hidden", result["text"])
        self.assertNotIn("noise", result["text"])
        self.assertEqual(result["links"], [{"label": "Dettagli", "url": "https://www.unica.it/info"}])

    def test_missing_main(self):
        with self.assertRaises(ValueError):
            public.extract("<body>test</body>", "https://www.unica.it/")

    def test_block_arbitrary_urls(self):
        with self.assertRaises(ValueError):
            public.download("https://example.com/")

    def test_cache(self):
        with patch.object(public, "download", return_value=HTML) as get:
            self.assertEqual(public.read_source("esami")["status"], "ok")
            self.assertTrue(public.read_source("esami")["cached"])
            get.assert_called_once()

    def test_network_failure(self):
        with patch.object(public, "download", side_effect=OSError):
            self.assertEqual(public.read_source("esami")["status"], "unavailable")

    def test_booking_not_performed(self):
        self.assertFalse(exam_booking_portal()["action_performed"])
        self.assertFalse(list_services()["booking_supported"])

class MCPTests(unittest.IsolatedAsyncioTestCase):
    async def test_stdio_protocol(self):
        params = StdioServerParameters(command=sys.executable, args=["-m", "unica_mcp.server"])
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                tools = await session.list_tools()
                self.assertEqual({t.name for t in tools.tools}, {"list_services", "read_unica_page", "exam_booking_portal", "integration_status", "search_exams", "get_lecture_schedule", "get_libretto", "get_fee_status"})
                self.assertTrue(all(t.annotations.readOnlyHint for t in tools.tools))
                result = await session.call_tool("list_services", {})
                self.assertFalse(result.isError)
                self.assertIn("services", result.structuredContent)
                invalid = await session.call_tool("read_unica_page", {"topic": "https://example.com"})
                self.assertTrue(invalid.isError)

if __name__ == "__main__":
    unittest.main()
