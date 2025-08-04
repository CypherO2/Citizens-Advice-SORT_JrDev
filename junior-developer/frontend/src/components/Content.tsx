"use client";

interface Source {
  title: string;
  source: string;
  favicon_url?: string;
}

interface ContentProps {
  content: string;
  sources: Source[];
}

export default function Content({ content, sources }: ContentProps) {
  // TODO: Implement the content component to render out the content and sources
  return (
    <>
      <div
        className="border-2 border-gray-300 p-5 rounded-md text-center"
        style={{ fontSize: "1rem" }}
        dangerouslySetInnerHTML={{ __html: content }}
      />

      <div className="">
        <h3 className="text-lg font-semibold mb-2">Sources</h3>
        <ul className="space-y-2">
          {sources.map((src) => (
            <li className="flex items-center space-x-2">
              {src.favicon_url && (
                <img
                  src={src.favicon_url}
                  alt={src.title}
                  width={16}
                  height={16}
                />
              )}
              <a
                href={src.source}
                className="text-blue-300 hover:underline"
                target="_blank"
                rel="noopener noreferrer"
              >
                {src.title}
              </a>
            </li>
          ))}
        </ul>
      </div>
    </>
  );
}
