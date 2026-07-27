export type ApiHealthResponse = {
  status: string;
  application: string;
  environment: string;
};

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";

export async function getApiHealth(): Promise<ApiHealthResponse> {
  const response = await fetch(`${API_BASE_URL}/api/health`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error(
      `백엔드 연결에 실패했습니다. HTTP ${response.status}`,
    );
  }

  return response.json() as Promise<ApiHealthResponse>;
}