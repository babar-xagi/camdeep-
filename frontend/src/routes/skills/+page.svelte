<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet } from '#lib/api';

	type Skill = { slug: string; name: string; short_description: string; icon: string | null };
	let skills = $state<Skill[]>([]);
	let error = $state('');

	onMount(async () => {
		try {
			skills = await apiGet<Skill[]>('/skills');
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load skills.';
		}
	});
</script>

<section class="mx-auto max-w-6xl px-4 py-16">
	<h1 class="text-5xl">The seven CAMDEEP skills</h1>
	<p class="mt-4 max-w-2xl text-navy/70">Each skill is taught as a one-month chapter with projects, worksheets, and trainer feedback.</p>
	{#if error}<p class="mt-8 text-red-700">{error}</p>{/if}
	<div class="mt-10 grid gap-5 md:grid-cols-2 lg:grid-cols-3">
		{#each skills as skill}
			<a href={`/skills/${skill.slug}`} class="rounded-2xl border border-navy/10 bg-white p-6">
				<p class="text-4xl">{skill.icon}</p>
				<h2 class="mt-4 text-2xl">{skill.name}</h2>
				<p class="mt-2 text-navy/70">{skill.short_description}</p>
			</a>
		{/each}
	</div>
</section>
