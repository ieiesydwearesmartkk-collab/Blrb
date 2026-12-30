from starlette.responses import JSONResponse

@mcp.custom_route("/orders", methods=["GET"])
async def web_orders(request):
    after = int(request.query_params.get("after", 0))
    return JSONResponse([o for o in orders if o["id"] > after],
                        headers={"Access-Control-Allow-Origin": "*"})

mcp.run(transport="streamable-http", host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000)))
